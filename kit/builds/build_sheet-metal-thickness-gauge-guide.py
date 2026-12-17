import sys, math
import os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from tr_kit import *

SLUG = "sheet-metal-thickness-gauge-guide"

# ---------- Cover: a sheet metal gauge wheel with a sheet in one slot ----------
CX, CY, R = 330, 262, 196
slots = ""
n = 14
for i in range(n):
    a = math.radians(i * 360 / n)
    w = 7 + i * 1.3  # slot width grows round the wheel
    if i == 0:
        continue
    ca, sa = math.cos(a), math.sin(a)
    # slot from the rim inward, ending in a round hole
    r1, r2 = R + 6, R - 34
    px, py = -sa, ca
    x1, y1 = CX + ca * r1, CY + sa * r1
    x2, y2 = CX + ca * r2, CY + sa * r2
    pts = [(x1 + px * w / 2, y1 + py * w / 2), (x2 + px * w / 2, y2 + py * w / 2),
           (x2 - px * w / 2, y2 - py * w / 2), (x1 - px * w / 2, y1 - py * w / 2)]
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + " Z"
    slots += f'<path d="{d}" fill="#fff" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
    hx, hy = CX + ca * (R - 46), CY + sa * (R - 46)
    slots += f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="{w/2 + 5:.1f}" fill="#fff" stroke="{INK}" stroke-width="4"/>'
cover_svg = f'''<svg viewBox="0 0 800 545" width="800" height="545" xmlns="http://www.w3.org/2000/svg">
<line x1="60" y1="490" x2="740" y2="490" {S}/>
<circle cx="{CX}" cy="{CY}" r="{R}" fill="{LSTEEL}" {S}/>
<circle cx="{CX}" cy="{CY}" r="{R - 70}" fill="none" stroke="{STEEL}" stroke-width="5"/>
{slots}
<circle cx="{CX}" cy="{CY}" r="34" fill="#fff" {S}/>
<!-- the slot in use, at 3 o'clock, with a sheet inserted -->
<rect x="{CX + R - 40}" y="{CY - 12}" width="52" height="24" fill="#fff" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>
<circle cx="{CX + R - 50}" cy="{CY}" r="17" fill="#fff" stroke="{INK}" stroke-width="5"/>
<path d="M{CX + R - 30} {CY - 9} L740 {CY - 9} L740 {CY + 9} L{CX + R - 30} {CY + 9} Z" fill="{RED}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>
<!-- stack of sheets -->
<path d="M560 420 L720 420 L720 436 L560 436 Z" fill="{LSTEEL}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>
<path d="M560 436 L720 436 L720 460 L560 460 Z" fill="{STEEL}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>
<path d="M560 460 L720 460 L720 490 L560 490 Z" fill="{LSTEEL}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>
</svg>'''

# ---------- Infographic 1 (early): same gauge number, two thicknesses ----------
rows = [  # gauge, US Standard Gauge (iron and steel, 1893) mm, American Wire Gauge mm
    (12, 2.78, 2.05), (14, 1.98, 1.63), (16, 1.59, 1.29), (18, 1.27, 1.02),
    (20, 0.95, 0.81), (22, 0.79, 0.64), (24, 0.64, 0.51),
]
W, LBL, SCALE = 732, 70, 200  # px per mm
y = 58
bars = ""
for g, us, awg in rows:
    bars += f'<text x="{LBL - 14}" y="{y + 21}" font-size="14" font-weight="800" fill="#1C1D20" text-anchor="end">{g} ga</text>'
    bars += f'<rect x="{LBL}" y="{y}" width="{us * SCALE:.0f}" height="15" rx="3" fill="#3A3E44"/>'
    bars += f'<text x="{LBL + us * SCALE + 8:.0f}" y="{y + 12}" font-size="12" font-weight="700" fill="#2B2E33">{us:.2f} mm</text>'
    bars += f'<rect x="{LBL}" y="{y + 18}" width="{awg * SCALE:.0f}" height="15" rx="3" fill="{RED}"/>'
    bars += f'<text x="{LBL + awg * SCALE + 8:.0f}" y="{y + 30}" font-size="12" font-weight="700" fill="#C1211A">{awg:.2f} mm</text>'
    y += 46
chart = f'''<div class='fig' style='padding:14px 10px 6px'><svg viewBox="0 0 {W} {y + 4}" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Inter, sans-serif">
<rect x="{LBL}" y="8" width="14" height="14" rx="3" fill="#3A3E44"/>
<text x="{LBL + 22}" y="20" font-size="12.5" font-weight="700" fill="#2B2E33">US Standard Gauge: iron and steel sheet (US law, 1893)</text>
<rect x="{LBL}" y="30" width="14" height="14" rx="3" fill="{RED}"/>
<text x="{LBL + 22}" y="42" font-size="12.5" font-weight="700" fill="#2B2E33">American Wire Gauge: non-ferrous sheet such as aluminium, copper, brass</text>
{bars}
</svg></div>'''
info_chart = card("Gauge chart", "Same gauge number, two different thicknesses",
    "Thickness in millimetres for gauges 12 to 24 in two common gauge systems. The higher the number, the thinner the sheet.",
    chart,
    callout="16 gauge is 1.59 mm in the US Standard Gauge for steel, but 1.29 mm in the American Wire Gauge. Ask for the thickness in millimetres.",
    src="Sources: US Code Title 15 §206, standard gauge for sheet and plate iron and steel (1893); US Bureau of Standards Letter Circular 24 (1922), American Wire Gage table. Rounded to 0.01 mm.")

# ---------- Infographic 2 (mid): galvanised sheet cross-section ----------
fig = f'''<svg viewBox="0 0 380 300" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Inter, sans-serif">
<text x="14" y="22" font-size="10" font-weight="800" fill="#6B7078">CROSS-SECTION, GALVANISED SHEET</text>
<!-- zinc top -->
<rect x="30" y="96" width="250" height="22" fill="#C9D3DA" stroke="{INK}" stroke-width="2.5"/>
<!-- base steel -->
<rect x="30" y="118" width="250" height="76" fill="{STEEL}" stroke="{INK}" stroke-width="2.5"/>
<!-- zinc bottom -->
<rect x="30" y="194" width="250" height="22" fill="#C9D3DA" stroke="{INK}" stroke-width="2.5"/>
<!-- break line on the left -->
<path d="M30 90 L22 120 L38 150 L22 180 L38 210 L30 222" fill="none" stroke="#fff" stroke-width="9"/>
<path d="M30 90 L22 120 L38 150 L22 180 L38 210 L30 222" fill="none" stroke="{INK}" stroke-width="2"/>
<!-- inner dimension: base steel -->
<line x1="300" y1="118" x2="300" y2="194" stroke="#2B2E33" stroke-width="2"/>
<path d="M300 118 l-4 8 h8 Z M300 194 l-4 -8 h8 Z" fill="#2B2E33"/>
<line x1="282" y1="118" x2="306" y2="118" stroke="#6B7078" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="282" y1="194" x2="306" y2="194" stroke="#6B7078" stroke-width="1" stroke-dasharray="3 3"/>
<!-- outer dimension: coated -->
<line x1="340" y1="96" x2="340" y2="216" stroke="{RED}" stroke-width="2"/>
<path d="M340 96 l-4 8 h8 Z M340 216 l-4 -8 h8 Z" fill="{RED}"/>
<line x1="282" y1="96" x2="346" y2="96" stroke="#6B7078" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="282" y1="216" x2="346" y2="216" stroke="#6B7078" stroke-width="1" stroke-dasharray="3 3"/>
<text x="155" y="252" font-size="10.5" font-weight="700" fill="#6B7078" text-anchor="middle">zinc layers drawn thicker than real</text>
{num_marker(150, 156, 1)}{num_marker(150, 107, 2)}{num_marker(150, 205, 2)}{num_marker(320, 156, 3)}{num_marker(362, 156, 4)}
</svg>'''
items = [
    ("Base steel", "the steel inside the coating"),
    ("Zinc coating", "galvanising adds a layer on each face, so the delivered sheet is base steel plus coating"),
    ("Design thickness", "CSSBI uses the base steel only for the design thickness of sheet steel"),
    ("Coated thickness", "CSSBI says the old Galvanised Sheet Gauge measured the coated sheet"),
]
info_galv = card("Galvanised sheet", "Galvanised sheet: which thickness is it?",
    "A galvanised sheet has two thicknesses: the steel inside, and the sheet with its zinc coating.",
    f"<div class='split'><div class='fig'>{fig}</div>{numbered(items)}</div>",
    callout="Write which one you mean on the drawing, for example: 1.5 mm base steel, galvanised.",
    src="Sources: Canadian Sheet Steel Building Institute (CSSBI) on sheet steel gauges and standard thicknesses; US Bureau of Standards Letter Circular 24 (1922). Simplified diagram, not to scale.")

out = save_and_render({
    "cover-sheet-metal-gauge-thickness": cover(cover_svg),
    "sheet-metal-gauge-chart-steel-vs-aluminium-mm": info_chart,
    "galvanised-sheet-thickness-diagram": info_galv,
}, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "posts", SLUG))
print(out)
