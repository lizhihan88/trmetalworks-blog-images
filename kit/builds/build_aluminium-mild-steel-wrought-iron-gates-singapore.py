import sys
import os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from tr_kit import *

SLUG = "aluminium-mild-steel-wrought-iron-gates-singapore"

# ---------- Cover: three gate leaves side by side (aluminium slats, mild steel bars, wrought-iron style) ----------
GY = 456          # ground line
TOP = 196         # top rail of the leaves
posts = ""
for x in (52, 286, 520, 754):
    posts += f'<rect x="{x}" y="150" width="34" height="{GY-150}" rx="4" fill="{STEEL}" {S}/>'
    posts += f'<rect x="{x-7}" y="136" width="48" height="18" rx="4" fill="{LSTEEL}" {S}/>'

# Leaf 1: aluminium, horizontal slats
L1 = (100, 272)
slats = ""
for y in range(TOP + 22, GY - 40, 30):
    slats += f'<rect x="{L1[0]+12}" y="{y}" width="{L1[1]-L1[0]-24}" height="16" rx="3" fill="{PALE}" stroke="{INK}" stroke-width="5"/>'
leaf1 = f'''<rect x="{L1[0]}" y="{TOP}" width="{L1[1]-L1[0]}" height="{GY-26-TOP}" rx="6" fill="#FFFFFF" {S}/>{slats}'''

# Leaf 2: mild steel, vertical bars
L2 = (334, 506)
bars = ""
for x in range(L2[0] + 26, L2[1] - 10, 30):
    bars += f'<line x1="{x}" y1="{TOP+6}" x2="{x}" y2="{GY-32}" stroke="{INK}" stroke-width="12" stroke-linecap="round"/>'
    bars += f'<line x1="{x}" y1="{TOP+6}" x2="{x}" y2="{GY-32}" stroke="{STEEL}" stroke-width="4" stroke-linecap="round"/>'
leaf2 = f'''<rect x="{L2[0]}" y="{TOP}" width="{L2[1]-L2[0]}" height="{GY-26-TOP}" rx="6" fill="none" stroke="{INK}" stroke-width="22" stroke-linejoin="round"/>
<rect x="{L2[0]}" y="{TOP}" width="{L2[1]-L2[0]}" height="{GY-26-TOP}" rx="6" fill="none" stroke="{LSTEEL}" stroke-width="8" stroke-linejoin="round"/>{bars}'''

# Leaf 3: wrought-iron style, arched top, bars with spear tips, scrolls and a red rosette
L3 = (568, 740)
cx3 = (L3[0] + L3[1]) / 2
arch = f'M{L3[0]} {GY-26} L{L3[0]} {TOP} Q{cx3} {TOP-70} {L3[1]} {TOP} L{L3[1]} {GY-26} Z'
def arch_y(x):
    # quadratic Bezier y at the x along the arch (symmetric), sampled
    best = None
    for i in range(201):
        t = i / 200
        bx = (1-t)**2*L3[0] + 2*(1-t)*t*cx3 + t**2*L3[1]
        by = (1-t)**2*TOP + 2*(1-t)*t*(TOP-70) + t**2*TOP
        if best is None or abs(bx - x) < abs(best[0] - x):
            best = (bx, by)
    return best[1]
wbars = ""
for x in range(L3[0] + 22, L3[1] - 8, 26):
    yt = arch_y(x)
    wbars += f'<line x1="{x}" y1="{yt:.0f}" x2="{x}" y2="300" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
    wbars += f'<line x1="{x}" y1="400" x2="{x}" y2="{GY-32}" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
    wbars += f'<path d="M{x-8} {yt-4:.0f} L{x} {yt-26:.0f} L{x+8} {yt-4:.0f} Z" fill="{INK}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
import math
scrolls = ""
for side in (-1, 1):
    # a spiral scroll on each side of the rosette, joined to it by a short bar
    cx, cy = cx3 + side * 52, 350
    pts = []
    for i in range(0, 121):
        t = i / 120 * 3.2 * math.pi          # about 1.6 turns
        r = 4 + 18 * (t / (3.2 * math.pi))
        a = t * side + (math.pi if side < 0 else 0)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    scrolls += f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
    xa = cx3 + side * 30
    scrolls += f'<line x1="{xa}" y1="350" x2="{pts[-1][0]:.1f}" y2="{pts[-1][1]:.1f}" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
    xo = L3[0] if side < 0 else L3[1]
    scrolls += f'<line x1="{xo}" y1="300" x2="{cx + side*6}" y2="330" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
    scrolls += f'<line x1="{xo}" y1="400" x2="{cx + side*6}" y2="370" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
leaf3 = f'''<path d="{arch}" fill="#FFFFFF" stroke="none"/>
{wbars}
<path d="{arch}" fill="none" stroke="{INK}" stroke-width="12" stroke-linejoin="round"/>
<line x1="{L3[0]}" y1="300" x2="{L3[1]}" y2="300" stroke="{INK}" stroke-width="9"/>
<line x1="{L3[0]}" y1="400" x2="{L3[1]}" y2="400" stroke="{INK}" stroke-width="9"/>
{scrolls}
<circle cx="{cx3}" cy="350" r="30" fill="{RED}" stroke="{INK}" stroke-width="9"/>
<circle cx="{cx3}" cy="350" r="10" fill="#FFFFFF" stroke="{INK}" stroke-width="5"/>'''

cover_svg = f'''<svg viewBox="0 0 800 545" width="800" height="545" xmlns="http://www.w3.org/2000/svg">
{leaf1}
{leaf2}
{leaf3}
{posts}
<line x1="28" y1="{GY}" x2="772" y2="{GY}" {S}/>
</svg>'''

# ---------- Infographic 1 (early): weight vs stiffness chart ----------
def ibeam(h, b, tf, tw, fill, scale=0.25):
    """Small I-beam cross-section glyph, drawn to scale (mm * scale), centred in a 90 x 90 box."""
    H, B, TF, TW = h*scale, b*scale, max(tf*scale, 2.5), max(tw*scale, 2.0)
    x0, y0 = 45 - B/2, 45 - H/2
    d = (f"M{x0} {y0} h{B} v{TF} h{-(B-TW)/2} v{H-2*TF} h{(B-TW)/2} v{TF} h{-B} v{-TF} "
         f"h{(B-TW)/2} v{-(H-2*TF)} h{-(B-TW)/2} Z")
    return f'<svg viewBox="0 0 90 90" width="66" height="66"><path d="{d}" fill="{fill}" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/></svg>'

rows = [
    ("Steel beam, 240 mm deep", "The starting point", 100, INK, ibeam(240, 120, 9.8, 6.2, "#5A5F66"), "100%"),
    ("Aluminium, same section", "About a third of the weight, but only a third as stiff", 33.3, STEEL, ibeam(240, 120, 9.8, 6.2, LSTEEL), "about 33%"),
    ("Aluminium as stiff, 240 mm deep", "Same depth, so the flanges get much heavier", 99, RED, ibeam(240, 240, 18.3, 12, "#F4C9C6"), "99%"),
    ("Aluminium as stiff, 300 mm deep", "A deeper section does the work", 60, RED, ibeam(300, 200, 12.9, 6, "#F4C9C6"), "60%"),
    ("Aluminium as stiff, 330 mm deep", "Deeper again, lighter again", 51, RED, ibeam(330, 200, 10, 6, "#F4C9C6"), "51%"),
]
chart = "<div style='background:#fff;border:1px solid #E1E4E7;border-radius:10px;padding:12px 16px 10px'>"
chart += ("<div style='display:flex;font-size:10px;font-weight:800;letter-spacing:.7px;text-transform:uppercase;color:#8A9097;padding-bottom:6px;border-bottom:1px solid #EEF0F2'>"
          "<div style='flex:0 0 74px'>Section</div><div style='flex:0 0 200px'>Beam</div><div style='flex:1'>Weight per metre, steel beam = 100%</div></div>")
for name, note, pct, col, glyph, lab in rows:
    chart += (f"<div style='display:flex;align-items:center;padding:6px 0;border-bottom:1px solid #F1F2F4'>"
              f"<div style='flex:0 0 74px;display:flex;justify-content:center'>{glyph}</div>"
              f"<div style='flex:0 0 200px;padding-right:10px'><div style='font-size:12.5px;font-weight:800;color:#1C1D20'>{name}</div>"
              f"<div style='font-size:10.5px;color:#6B7078;margin-top:2px;line-height:1.3'>{note}</div></div>"
              f"<div style='flex:1;display:flex;align-items:center;gap:8px'>"
              f"<div style='height:20px;width:{pct*3.3:.0f}px;background:{col};border-radius:3px'></div>"
              f"<div style='font-size:13px;font-weight:800;color:#1C1D20;white-space:nowrap'>{lab}</div></div></div>")
chart += ("<div style='display:flex;gap:16px;margin-top:9px;font-size:10.5px;color:#4A4E55'>"
          f"<span><span style='display:inline-block;width:10px;height:10px;background:{INK};border-radius:2px;margin-right:5px'></span>Steel</span>"
          f"<span><span style='display:inline-block;width:10px;height:10px;background:{STEEL};border-radius:2px;margin-right:5px'></span>Aluminium, same section (less stiff)</span>"
          f"<span><span style='display:inline-block;width:10px;height:10px;background:{RED};border-radius:2px;margin-right:5px'></span>Aluminium, as stiff as the steel beam</span></div>")
chart += "</div>"
info_weight = card("Weight vs stiffness", "How much lighter is aluminium, really?",
    "Aluminium weighs a third of steel, section for section, but it is also a third as stiff. European Aluminium's design guide shows what that means for a beam.",
    chart,
    callout="Deeper sections are how aluminium stays both stiff and light. On a wide gate leaf, ask which sections the fabricator plans to use.",
    src="Source: European Aluminium, Design of aluminium structures: introduction to Eurocode 9 with worked examples (2020), section 5.2 and Table 5.1. A beam example, not a gate. Sections drawn to scale.")

# ---------- Infographic 2 (mid): three material cards ----------
def mcard(name, tag, bg, rows):
    r = "".join(f"<div class='k'>{k}</div><div class='v'>{v}</div>" for k, v in rows)
    return (f"<div class='gcard'><div class='top' style='background:{bg}'><div class='g' style='font-size:21px'>{name}</div>"
            f"<div class='t'>{tag}</div></div><div class='in'>{r}</div></div>")

cards = "<div class='cards3'>" + "".join([
    mcard("Aluminium", "Light, no red rust", "#7D8992", [
        ("Weight", "About a third of steel, section for section"),
        ("Stiffness", "A third of steel's, so wide leaves need deeper sections"),
        ("Rust", "No red rust; an oxide film protects it. Salt and contact with other metals can still corrode it"),
        ("Finish to ask for", "Chemical pre-treatment, then powder coat"),
        ("Check", "Insulate it from steel, stainless steel, copper or brass parts, for example with neoprene"),
    ]),
    mcard("Mild steel", "Stiff, needs a good finish", "#4A4E55", [
        ("Weight", "About three times aluminium's, section for section"),
        ("Stiffness", "Three times aluminium's for the same section"),
        ("Rust", "Rusts wherever the coating is broken"),
        ("Finish to ask for", "Hot-dip galvanised, then powder coat (a duplex system)"),
        ("Check", "Touch up chips early"),
    ]),
    mcard("Wrought-iron style", "Often mild steel with ornament", INK, [
        ("Weight", "As mild steel, plus the ornament"),
        ("Stiffness", "As mild steel"),
        ("Rust", "As mild steel"),
        ("Finish to ask for", "Hot-dip galvanised, then paint or powder coat"),
        ("Check", "Ask if the quote means the metal or the style; more joints to coat and check"),
    ]),
]) + "</div>"
info_cards = card("Gate materials", "Aluminium, mild steel or wrought-iron style?",
    "How the three common gate options compare, and what to ask for on the quote.",
    cards,
    callout="Ask every quote to state the metal, the section sizes, the finish and the finished weight. Then you are comparing the same gate.",
    src="TR Metalworks guide. Sources: European Aluminium (weight, stiffness); Aluminium Federation (corrosion); CAMEO, Museum of Fine Arts, Boston (wrought iron); American Galvanizers Association (duplex systems).")

out = save_and_render({
    "cover-aluminium-mild-steel-wrought-iron-gates-singapore": cover(cover_svg),
    "aluminium-vs-steel-gate-weight-stiffness": info_weight,
    "aluminium-mild-steel-wrought-iron-gates-compared-singapore": info_cards,
}, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "posts", SLUG))
print(out)
