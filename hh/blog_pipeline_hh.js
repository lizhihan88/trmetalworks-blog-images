async function() {
  // Happy Homes blog pipeline (copy of the TR pipeline v2, 17 Dec 2026). For every postN.json + postN.html in `files`:
  // import images by URL, convert HTML -> Ricos, size tables, insert images, add FAQ (visible + JSON-LD),
  // create the draft and schedule it. If the slug already exists, only add missing images to it.
  const MEMBER = "f0ceb06e-8154-4bb8-aa86-fb9f125386d9"; // Happy Homes blog author (same as the existing HH posts)
  const SITE = "https://www.happyhomes.sg";
  const PLUGINS = ["HEADING", "LINK", "TABLE", "DIVIDER", "TEXT_HIGHLIGHT", "TEXT_COLOR", "IMAGE"];
  const BLOG = "https://www.wixapis.com/blog/v3";
  const esc = s => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  const txt = n => ((n.textData && n.textData.text) || "") + (n.nodes || []).map(txt).join("");

  const importImage = async (url, name) => {
    const r = await wix.request({ method: "POST", url: "https://www.wixapis.com/site-media/v1/files/import", body: { url, mediaType: "IMAGE", displayName: name } });
    return r.data.file.id;
  };
  const imageNode = (id, w, h, alt) => ({
    type: "IMAGE", id: "", nodes: [],
    imageData: { containerData: { width: { size: "CONTENT" }, alignment: "CENTER" }, image: { src: { id }, width: w, height: h }, altText: alt }
  });
  const hasImage = (nodes, id) => JSON.stringify(nodes).includes(id);
  // Insert each image after the first paragraph that follows the H2 whose text matches `after`.
  const insertImages = (nodes, imgs) => {
    const missed = [];
    const placed = [];
    for (const im of imgs) {
      const hi = nodes.findIndex(n => n.type === "HEADING" && txt(n).trim().toLowerCase() === im.after.trim().toLowerCase());
      if (hi < 0) { missed.push(im.after); continue; }
      let at = hi + 1;
      if (nodes[at] && nodes[at].type === "PARAGRAPH") at += 1;
      placed.push({ at, node: imageNode(im.id, im.width, im.height, im.alt) });
    }
    placed.sort((a, b) => b.at - a.at).forEach(p => nodes.splice(p.at, 0, p.node));
    return missed;
  };
  const prepImages = async meta => {
    const out = [];
    for (const im of (meta.images || [])) {
      const name = im.url.split("/").pop();
      out.push({ ...im, id: await importImage(im.url, name) });
    }
    return out;
  };

  let offset = 0, all = [];
  while (true) {
    const r = await wix.request({ method: "GET", url: BLOG + "/draft-posts?paging.limit=100&paging.offset=" + offset });
    const items = r.data.draftPosts || [];
    all = all.concat(items);
    if (items.length < 100) break;
    offset += 100;
  }

  const metas = files.filter(f => /\.json$/.test(f.path)).sort((a, b) => a.path.localeCompare(b.path));
  const results = [];
  for (const mf of metas) {
    const base = mf.path.replace(/\.json$/, "");
    try {
      const meta = JSON.parse(mf.content);
      const dup = all.find(d => d.seoSlug === meta.slug || d.title === meta.title);
      if (dup) {
        // Existing post: add the cover and any missing in-article images, keep everything else.
        if (!meta.images && !meta.coverUrl) { results.push({ slug: meta.slug, skipped: "exists", id: dup.id, status: dup.status }); continue; }
        const g = await wix.request({ method: "GET", url: BLOG + "/draft-posts/" + dup.id + "?fieldsets=RICH_CONTENT" });
        const dp = g.data.draftPost;
        if (dp.status === "PUBLISHED" && dp.hasUnpublishedChanges) { results.push({ slug: meta.slug, skipped: "published post has unpublished edits; not touched", id: dup.id }); continue; }
        const nodes = dp.richContent.nodes;
        const imgs = (await prepImages(meta)).filter(im => !hasImage(nodes, im.id));
        const missed = insertImages(nodes, imgs);
        const upd = { id: dp.id, memberId: dp.memberId, richContent: { ...dp.richContent, nodes } };
        if (meta.coverUrl) {
          const cid = await importImage(meta.coverUrl, meta.coverUrl.split("/").pop());
          upd.media = { wixMedia: { image: { id: cid } }, displayed: true, custom: true, altText: meta.coverAlt };
        }
        let body;
        if (dp.status === "SCHEDULED") body = { draftPost: upd, action: "UPDATE_SCHEDULE", scheduledPublishDate: dp.scheduledPublishDate };
        else if (dp.status === "PUBLISHED") body = { draftPost: upd, action: "UPDATE_PUBLISH" };
        else body = { draftPost: upd, action: "UPDATE" };
        const r = await wix.request({ method: "PATCH", url: BLOG + "/draft-posts/" + dp.id, body });
        results.push({ slug: meta.slug, id: dp.id, updated: true, status: r.data.draftPost.status, scheduledPublishDate: r.data.draftPost.scheduledPublishDate || null, imagesAdded: imgs.length - missed.length, headingsNotFound: missed });
        continue;
      }

      let html = files.find(f => f.path === base + ".html").content;
      const faqHtml = "<h2>Frequently asked questions</h2>" + meta.faq.map(x => "<h3>" + esc(x.q) + "</h3><p>" + esc(x.a) + "</p>").join("");
      html = html.replace("<!--FAQ-->", faqHtml);
      const parts = html.split(/(?=<h2[\s>])/i);
      const chunks = [];
      let cur = "";
      for (const p of parts) {
        if (cur && (cur.length + p.length) > 9000) { chunks.push(cur); cur = p; } else { cur += p; }
      }
      if (cur) chunks.push(cur);
      let nodes = [];
      for (const c of chunks) {
        if (c.length > 10000) throw new Error("Section too long for converter: " + c.length + " chars");
        const r = await wix.request({ method: "POST", url: "https://www.wixapis.com/ricos/v1/ricos-document/convert/to-ricos", body: { html: c, options: { plugins: PLUGINS } } });
        nodes = nodes.concat(r.data.document.nodes || []);
      }
      const walk = n => {
        const decs = n.textData && n.textData.decorations ? n.textData.decorations : [];
        for (const d of decs) {
          const link = d.type === "LINK" && d.linkData && d.linkData.link;
          if (link && link.url && !link.url.startsWith(SITE)) link.target = "BLANK";
        }
        (n.nodes || []).forEach(walk);
      };
      nodes.forEach(walk);
      const tableIssues = [];
      for (const n of nodes.filter(x => x.type === "TABLE")) {
        const rows = n.nodes || [];
        const counts = rows.map(x => (x.nodes || []).length);
        const cols = Math.max(...counts);
        if (counts.some(c => c !== cols)) tableIssues.push(counts.join(","));
        const len = new Array(cols).fill(0);
        rows.forEach(x => (x.nodes || []).forEach((c, i) => { len[i] += txt(c).length; }));
        const total = len.reduce((a, b) => a + b, 0) || 1;
        n.tableData = Object.assign({}, n.tableData || {}, {
          dimensions: { colsWidthRatio: len.map(l => Math.max(2, Math.round(l / total * 20))), rowsHeight: rows.map(() => 47), colsMinWidth: new Array(cols).fill(120) },
          rowHeader: true
        });
      }
      if (tableIssues.length) throw new Error("Table rows have unequal cell counts (" + tableIssues.join(" | ") + "). Never leave a table cell empty.");
      const imgs = await prepImages(meta);
      const missed = insertImages(nodes, imgs);
      const v = await wix.request({ method: "POST", url: "https://www.wixapis.com/ricos/v1/ricos-document/validate", body: { document: { nodes }, plugins: PLUGINS, fixDocument: true } });
      const doc = v.data.validDocument && v.data.validDocument.nodes ? v.data.validDocument : { nodes };
      let coverId = meta.coverId;
      if (meta.coverUrl) coverId = await importImage(meta.coverUrl, meta.coverUrl.split("/").pop());
      const ld = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": meta.faq.map(x => ({ "@type": "Question", "name": x.q, "acceptedAnswer": { "@type": "Answer", "text": x.a } }))
      };
      const draftPost = {
        title: meta.title,
        memberId: MEMBER,
        excerpt: meta.excerpt,
        categoryIds: meta.categoryIds,
        seoSlug: meta.slug,
        commentingEnabled: true,
        richContent: doc,
        media: { wixMedia: { image: { id: coverId } }, displayed: true, custom: true, altText: meta.coverAlt },
        seoData: {
          tags: [
            { type: "title", children: meta.seoTitle },
            { type: "meta", props: { name: "description", content: meta.metaDescription } },
            { type: "script", props: { type: "application/ld+json" }, children: JSON.stringify(ld) }
          ]
        }
      };
      const created = await wix.request({ method: "POST", url: BLOG + "/draft-posts", body: { draftPost, publish: false, fieldsets: ["URL"] } });
      const id = created.data.draftPost.id;
      const sched = await wix.request({ method: "PATCH", url: BLOG + "/draft-posts/" + id, body: { draftPost: { id }, action: "UPDATE_SCHEDULE", scheduledPublishDate: meta.publishAtUtc, fieldsets: ["URL"] } });
      const dp = sched.data.draftPost;
      const types = {};
      doc.nodes.forEach(n => { types[n.type] = (types[n.type] || 0) + 1; });
      results.push({ slug: meta.slug, id, status: dp.status, scheduledPublishDate: dp.scheduledPublishDate, url: dp.url ? dp.url.base + dp.url.path : null, minutesToRead: dp.minutesToRead, violations: (v.data.violations || []).length, nodeTypes: types, headingsNotFound: missed });
    } catch (e) {
      results.push({ file: mf.path, error: String(e && e.message ? e.message : e).slice(0, 500) });
    }
  }
  return results;
}
