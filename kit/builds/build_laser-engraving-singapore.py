import sys, math
import os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from tr_kit import *

SLUG = "laser-engraving-singapore"

# ---------- Cover: a laser head engraving lines into a steel plate, red beam ----------
def P(u, v):
    # a point on the plate's top face: u along the front edge, v into the depth
    return 120 + 420 * u + 130 * v, 392 - 90 * v


def line_uv(u0, u1, v, w_out=12, w_in=5):
    x0, y0 = P(u0, v)
    x1, y1 = P(u1, v)
    return (f'<line x1="{x0:.0f}" y1="{y0:.0f}" x2="{x1:.0f}" y2="{y1:.0f}" stroke="{INK}" stroke-width="{w_out}" stroke-linecap="round"/>'
            f'<line x1="{x0:.0f}" y1="{y0:.0f}" x2="{x1:.0f}" y2="{y1:.0f}" stroke="{STEEL}" stroke-width="{w_in}" stroke-linecap="round"/>')


plate = f'''<path d="M120 392 L540 392 L670 302 L250 302 Z" fill="{LSTEEL}" {S}/>
<path d="M120 392 L540 392 L540 428 L120 428 Z" fill="{STEEL}" {S}/>
<path d="M540 392 L670 302 L670 338 L540 428 Z" fill="{STEEL}" {S}/>'''
grooves = line_uv(0.10, 0.52, 0.30) + line_uv(0.10, 0.44, 0.50) + line_uv(0.10, 0.36, 0.70)
# an engraved ring on the right of the plate
ring = []
for k in range(41):
    a = 2 * math.pi * k / 40
    ring.append(P(0.76 + 0.11 * math.cos(a), 0.50 + 0.30 * math.sin(a)))
rd = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in ring) + " Z"
grooves += f'<path d="{rd}" fill="none" stroke="{INK}" stroke-width="12" stroke-linejoin="round"/>'
grooves += f'<path d="{rd}" fill="none" stroke="{STEEL}" stroke-width="5" stroke-linejoin="round"/>'
bx, by = P(0.36, 0.70)          # where the beam meets the plate (end of the line being engraved)
HX = round(bx)
head = f'''<rect x="150" y="58" width="500" height="34" rx="8" fill="{STEEL}" {S}/>
<rect x="{HX - 70}" y="80" width="140" height="120" rx="14" fill="{LSTEEL}" {S}/>
<circle cx="{HX}" cy="128" r="20" fill="#3A3E44" stroke="{INK}" stroke-width="8"/>
<circle cx="{HX - 6}" cy="122" r="6" fill="#9AA5AE"/>
<path d="M{HX - 30} 200 L{HX + 30} 200 L{HX + 14} 244 L{HX - 14} 244 Z" fill="{STEEL}" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>'''
beam = (f'<line x1="{HX}" y1="246" x2="{bx:.0f}" y2="{by:.0f}" stroke="#F7C9C5" stroke-width="22" stroke-linecap="round"/>'
        f'<line x1="{HX}" y1="246" x2="{bx:.0f}" y2="{by:.0f}" stroke="{RED}" stroke-width="9" stroke-linecap="round"/>')
sparks = ""
for ang, ln in [(150, 34), (170, 42), (20, 36), (5, 30), (135, 26), (40, 26)]:
    a = math.radians(ang)
    x1, y1 = bx + math.cos(a) * 16, by - math.sin(a) * 10
    x2, y2 = bx + math.cos(a) * (16 + ln), by - math.sin(a) * (10 + ln * 0.6)
    sparks += f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="{RED}" stroke-width="6" stroke-linecap="round"/>'
spot = f'<ellipse cx="{bx:.0f}" cy="{by:.0f}" rx="13" ry="7" fill="#fff" stroke="{RED}" stroke-width="6"/>'
cover_svg = f'''<svg viewBox="0 0 800 545" width="800" height="545" xmlns="http://www.w3.org/2000/svg">
<line x1="60" y1="478" x2="740" y2="478" {S}/>
<rect x="96" y="428" width="608" height="50" fill="{PALE}" stroke="{INK}" stroke-width="8"/>
{plate}
{grooves}
{beam}
{sparks}
{spot}
{head}
</svg>'''

# ---------- Infographic A (early): three ways a laser marks metal ----------
info_methods = card("Laser marking methods", "Engraving, annealing or coating removal?",
    "Three ways a laser can mark metal. Each one looks different and suits different parts.",
    cards3([
        ("Engraving", "Vaporises a shallow groove", "#2B2E33",
         "Marks that must stand up to wear. TRUMPF puts typical depth at 10 to 50 μm.",
         "Material is removed, leaving a groove with a small rim of melted metal."),
        ("Annealing", "Heats metal to just below melting", "#6B7078",
         "Steel and titanium parts that must stay smooth, such as medical products and cooking utensils.",
         "Not for aluminium. TRUMPF says the colours hold up to about 200 °C."),
        ("Removal", "Takes off paint, ink or anodising", RED,
         "Painted or anodised parts, for a high-contrast mark where the base layer shows through.",
         "It needs a coated part. On bare metal there is no layer to remove."),
    ]),
    callout="Say whether you need a groove you can feel, or a mark you can see on a smooth surface. That decides the method.",
    src="Sources: TWI, The different mechanisms by which a laser can mark a surface; TRUMPF, What is laser engraving? and Annealing.")

# ---------- Infographic B (mid): vector vs raster engraving ----------
CX1, CX2, CY, R = 100, 280, 132, 52
# vector: the outline, with nodes and direction arrows
nodes = ""
for k in range(4):
    a = math.radians(45 + k * 90)
    nodes += f'<rect x="{CX1 + R * math.cos(a) - 5:.1f}" y="{CY + R * math.sin(a) - 5:.1f}" width="10" height="10" fill="#fff" stroke="{INK}" stroke-width="2.5"/>'
arrow1 = f'<path d="M{CX1 + R} {CY - 4} l-7 10 l14 0 Z" fill="{RED}"/>'
arrow2 = f'<path d="M{CX1 - R} {CY + 4} l-7 -10 l14 0 Z" fill="{RED}"/>'
vec = (f'<circle cx="{CX1}" cy="{CY}" r="{R}" fill="none" stroke="{RED}" stroke-width="5"/>'
       f'{nodes}{arrow1}{arrow2}'
       f'<circle cx="{CX1}" cy="{CY - R}" r="7" fill="#fff" stroke="{RED}" stroke-width="4"/>')
# raster: back-and-forth scan lines, dark where the shape is
ras = ""
y = CY - R + 4
row = 0
while y < CY + R:
    half = math.sqrt(max(R * R - (y - CY) ** 2, 0))
    x0, x1 = CX2 - R - 16, CX2 + R + 16
    ras += f'<line x1="{x0}" y1="{y:.1f}" x2="{x1}" y2="{y:.1f}" stroke="{STEEL}" stroke-width="1.5" stroke-dasharray="3 3"/>'
    ras += f'<line x1="{CX2 - half:.1f}" y1="{y:.1f}" x2="{CX2 + half:.1f}" y2="{y:.1f}" stroke="{INK}" stroke-width="5"/>'
    # turn-round loops at the ends, alternating sides
    yn = y + 8
    if yn < CY + R:
        if row % 2 == 0:
            ras += f'<path d="M{x1} {y:.1f} Q{x1 + 8} {y + 4:.1f} {x1} {yn:.1f}" fill="none" stroke="{STEEL}" stroke-width="1.5"/>'
        else:
            ras += f'<path d="M{x0} {y:.1f} Q{x0 - 8} {y + 4:.1f} {x0} {yn:.1f}" fill="none" stroke="{STEEL}" stroke-width="1.5"/>'
    y = yn
    row += 1
ras += f'<path d="M{CX2 + R + 16} {CY - R + 4} l-9 -5 l0 10 Z" fill="{RED}"/>'
# pixel icon for the raster file and a path icon for the vector file
pix = ""
cells = [(0, 2), (1, 1), (1, 2), (2, 0), (2, 1), (2, 2), (3, 0), (3, 1), (3, 2)]
for cx_, cy_ in cells:
    pix += f'<rect x="{CX2 - 26 + cx_ * 13}" y="{238 + cy_ * 13}" width="12" height="12" fill="{INK}"/>'
pix += f'<rect x="{CX2 - 27}" y="237" width="54" height="41" fill="none" stroke="{STEEL}" stroke-width="1.5"/>'
pathicon = (f'<path d="M{CX1 - 30} 272 C {CX1 - 20} 236, {CX1 + 20} 236, {CX1 + 30} 272" fill="none" stroke="{INK}" stroke-width="3"/>'
            f'<rect x="{CX1 - 35}" y="267" width="10" height="10" fill="#fff" stroke="{INK}" stroke-width="2.5"/>'
            f'<rect x="{CX1 + 25}" y="267" width="10" height="10" fill="#fff" stroke="{INK}" stroke-width="2.5"/>'
            f'<rect x="{CX1 - 5}" y="240" width="10" height="10" fill="#fff" stroke="{INK}" stroke-width="2.5"/>')
fig = f'''<svg viewBox="0 0 380 300" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Inter, sans-serif">
<line x1="190" y1="14" x2="190" y2="290" stroke="#E1E4E7" stroke-width="2"/>
<text x="{CX1}" y="30" font-size="11" font-weight="800" fill="#2B2E33" text-anchor="middle">VECTOR</text>
<text x="{CX2}" y="30" font-size="11" font-weight="800" fill="#2B2E33" text-anchor="middle">RASTER</text>
{vec}
{ras}
<text x="{CX1}" y="222" font-size="9.5" font-weight="700" fill="#6B7078" text-anchor="middle">FILE: PATHS</text>
<text x="{CX2}" y="222" font-size="9.5" font-weight="700" fill="#6B7078" text-anchor="middle">FILE: PIXELS</text>
{pathicon}
{pix}
{num_marker(CX1 + 46, 66, 1)}
{num_marker(CX2 + 62, 196, 2)}
{num_marker(CX1 + 56, 252, 3)}
{num_marker(CX2 + 50, 252, 4)}
</svg>'''
items = [
    ("Vector engraving", "the beam follows each line, like laser cutting at low power; suits thin lines"),
    ("Raster engraving", "the beam works back and forth, line by line, point by point; suits filled letters and images"),
    ("Vector file", "made of paths, such as a DXF drawn in CAD"),
    ("Raster file", "made of pixels, such as a photo or a scanned logo"),
]
info_files = card("Engraving files", "Vector or raster: which file to send",
    "The laser handles lines and filled areas differently, so the file you send changes how the job runs.",
    f"<div class='split'><div class='fig'>{fig}</div>{numbered(items)}</div>",
    callout="Send a vector file when you can. A pixel image of a logo may need redrawing before it can be engraved as clean lines.",
    src="Source: Trotec, Raster engraving vs. vector engraving. Simplified diagram, not to scale.")

out = save_and_render({
    "cover-laser-engraving-singapore": cover(cover_svg),
    "laser-engraving-vs-annealing-vs-coating-removal": info_methods,
    "vector-vs-raster-laser-engraving-files": info_files,
}, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "posts", SLUG))
print(out)
