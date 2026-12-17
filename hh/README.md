# Happy Homes blog images and pipeline

Used by the "Happy Homes blog autopilot" scheduled task (set up 17 Dec 2026).

- `hh_kit.py`: the TR kit restyled in Happy Homes colours (cream, navy, orange, mint, peach). Same helpers as `kit/tr_kit.py`: `cover(svg)`, `card(pill, title, sub, body, callout, note, src)`, `checklist(items)`, `save_and_render(pages, outdir)`, plus `.price` and `.bars` CSS for price tables and bar charts. Footer mark: house icon + happyhomes.sg.
- Examples: `build_kitchen.py`, `build_vinyl_wrap.py`.
- Builds go in `hh/builds/build_<slug>.py` and write to `hh/posts/<slug>/` (cover + 2 infographics, 1600 px).
- Image URLs: `https://raw.githubusercontent.com/lizhihan88/trmetalworks-blog-images/main/hh/posts/<slug>/<file>.png`
- `blog_pipeline_hh.js`: the Wix publishing code (TR pipeline v2 with the Happy Homes author and site URL). Pass its whole content as the ExecuteWixAPI `code` on site 34ac666a-6d3b-4174-bcaa-fa173eef378f, with each post as postN.json + postN.html in `files`.

Run builds from `hh/`: `cd hh && python3 builds/build_<slug>.py` (the scripts import `hh_kit` from the parent folder; add `sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))` at the top). Delete the `.html` and `_jobs.json` files before committing.
