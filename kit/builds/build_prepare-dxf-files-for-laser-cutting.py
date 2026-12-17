import sys
import os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from tr_kit import *

SLUG = "prepare-dxf-files-for-laser-cutting"

# ---------- Cover: CAD drawing on a monitor, and the same part cut from steel ----------
def lpart(x0, y0, s):
    # L-shaped bracket outline, origin at top-left, scale s
    pts = [(0, 0), (160, 0), (160, 50), (60, 50), (60, 130), (0, 130)]
    return " ".join(f"{x0 + x * s:.0f},{y0 + y * s:.0f}" for x, y in pts)

screen_part = lpart(185, 140, 1.0)
nodes = ""
for x, y in [(185, 140), (345, 140), (345, 190), (245, 190), (245, 270), (185, 270)]:
    nodes += f'<rect x="{x-5}" y="{y-5}" width="10" height="10" fill="#fff" stroke="{INK}" stroke-width="2.5"/>'
cut_part = lpart(530, 250, 1.15)
cover_svg = f'''<svg viewBox="0 0 800 545" width="800" height="545" xmlns="http://www.w3.org/2000/svg">
<line x1="70" y1="470" x2="730" y2="470" {S}/>
<!-- monitor -->
<rect x="95" y="70" width="380" height="270" rx="18" fill="{STEEL}" {S}/>
<rect x="122" y="96" width="326" height="218" rx="6" fill="#fff" stroke="{INK}" stroke-width="6"/>
<path d="M262 340 L308 340 L318 420 L252 420 Z" fill="{LSTEEL}" {S}/>
<rect x="200" y="420" width="170" height="26" rx="8" fill="{STEEL}" {S}/>
<!-- drawing on screen -->
<polygon points="{screen_part}" fill="none" stroke="{RED}" stroke-width="6" stroke-linejoin="miter"/>
<circle cx="210" cy="165" r="11" fill="none" stroke="{INK}" stroke-width="4"/>
<circle cx="310" cy="165" r="11" fill="none" stroke="{INK}" stroke-width="4"/>
{nodes}
<line x1="395" y1="250" x2="395" y2="290" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>
<line x1="375" y1="270" x2="415" y2="270" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>
<!-- arrow to the cut part -->
<path d="M470 190 Q560 150 600 220" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round" stroke-dasharray="14 12"/>
<path d="M584 214 L606 232 L612 204 Z" fill="{INK}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>
<!-- cut steel part -->
<polygon points="{cut_part}" fill="{LSTEEL}" {S}/>
<circle cx="558" cy="279" r="13" fill="#fff" stroke="{INK}" stroke-width="6"/>
<circle cx="673" cy="279" r="13" fill="#fff" stroke="{INK}" stroke-width="6"/>
</svg>'''

# ---------- Infographic 1 (early): which file is for what ----------
info_files = card("File types", "Which file to send for laser cutting",
    "Send the DXF for cutting and a PDF for checking. Here is what each file is for.",
    cards3([
        ("DXF", "Drawing interchange format", "#2B2E33",
         "The flat parts to be cut, drawn at 1:1 in millimetres, with cut lines only.",
         "Every line in the file becomes a cut, so take out dimensions, notes and frames."),
        ("DWG", "AutoCAD's own drawing file", "#6B7078",
         "Sending the full drawing when you can't export a clean DXF yourself.",
         "Say which layers or views are the parts to cut, and which are notes."),
        ("PDF", "Dimensioned drawing", RED,
         "Checking sizes, quantities, finish and notes against the DXF.",
         "A PDF alone is not a cut file. The outlines still have to be drawn."),
    ]),
    callout="The pair to send: a clean DXF of the parts, plus a PDF with dimensions, material, thickness and quantity.",
    src="TR Metalworks guide. Sources: Autodesk AutoCAD help, About Importing and Exporting DXF Files; Carnegie Mellon University IDeATe, Generating a DXF File.")

# ---------- Infographic 2 (mid): five things to fix in a DXF ----------
fig = f'''<svg viewBox="0 0 380 300" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Inter, sans-serif">
<text x="14" y="20" font-size="10" font-weight="800" fill="#6B7078">A DXF WITH FIVE PROBLEMS</text>
<!-- frame / title block -->
<rect x="10" y="30" width="360" height="262" fill="none" stroke="#9AA5AE" stroke-width="2"/>
<rect x="250" y="246" width="120" height="46" fill="#F3F4F5" stroke="#9AA5AE" stroke-width="2"/>
<line x1="250" y1="262" x2="370" y2="262" stroke="#9AA5AE" stroke-width="1.5"/>
<line x1="250" y1="277" x2="370" y2="277" stroke="#9AA5AE" stroke-width="1.5"/>
<line x1="310" y1="246" x2="310" y2="292" stroke="#9AA5AE" stroke-width="1.5"/>
<!-- part outline with a gap at the inside corner -->
<path d="M60 90 L240 90 L240 140 L134 140" fill="none" stroke="{INK}" stroke-width="3.5" stroke-linejoin="miter"/>
<path d="M120 154 L120 230 L60 230 L60 90" fill="none" stroke="{INK}" stroke-width="3.5" stroke-linejoin="miter"/>
<circle cx="124" cy="144" r="17" fill="rgba(215,38,30,0.10)" stroke="{RED}" stroke-width="2" stroke-dasharray="4 3"/>
<!-- duplicate line on the top edge -->
<line x1="80" y1="86" x2="220" y2="86" stroke="{RED}" stroke-width="2.5"/>
<!-- holes -->
<circle cx="88" cy="115" r="9" fill="none" stroke="{INK}" stroke-width="3"/>
<circle cx="210" cy="115" r="9" fill="none" stroke="{INK}" stroke-width="3"/>
<!-- dimension -->
<line x1="60" y1="62" x2="240" y2="62" stroke="#6B7078" stroke-width="1.5"/>
<path d="M60 62 l8 -4 v8 Z M240 62 l-8 -4 v8 Z" fill="#6B7078"/>
<line x1="60" y1="56" x2="60" y2="84" stroke="#6B7078" stroke-width="1"/>
<line x1="240" y1="56" x2="240" y2="84" stroke="#6B7078" stroke-width="1"/>
<text x="150" y="56" font-size="11" font-weight="700" fill="#6B7078" text-anchor="middle">180</text>
<!-- text left as a font -->
<text x="168" y="216" font-size="30" font-weight="800" fill="none" stroke="{INK}" stroke-width="1.6">OAR</text>
{num_marker(272, 62, 1)}{num_marker(310, 232, 2)}{num_marker(150, 162, 3)}{num_marker(272, 92, 4)}{num_marker(152, 186, 5)}
</svg>'''
items = [
    ("Dimensions and notes", "every line in the file is cut, so move them to the PDF"),
    ("Title block and frame", "delete them, or the laser cuts a rectangle round your part"),
    ("A gap in an outline", "join each part into one closed outline; check the corners"),
    ("A duplicate line", "two lines on one edge can be cut twice; AutoCAD's OVERKILL removes them"),
    ("Text left as a font", "convert it to outlines; add bridges to keep the middles of O, A and R"),
]
info_fix = card("DXF check", "Five things to fix before you send a DXF",
    "A simplified drawing with the five problems we'd look for before a part is cut.",
    f"<div class='split'><div class='fig'>{fig}</div>{numbered(items)}</div>",
    callout="Before sending, measure one known size in the exported DXF. If it reads right in millimetres, the scale and units are right.",
    src="Sources: Carnegie Mellon University IDeATe, Generating a DXF File; Autodesk AutoCAD help, OVERKILL. Simplified diagram, not to scale.")

out = save_and_render({
    "cover-dxf-file-laser-cutting": cover(cover_svg),
    "dxf-dwg-pdf-files-compared-laser-cutting": info_files,
    "dxf-file-problems-laser-cutting-diagram": info_fix,
}, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "posts", SLUG))
print(out)
