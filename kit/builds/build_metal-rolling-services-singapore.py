import sys, math
import os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from tr_kit import *

SLUG = "metal-rolling-services-singapore"

def arc_path(cx, cy, r, a0, a1):
    """SVG arc from angle a0 to a1 (degrees, clockwise on screen), large-arc chosen automatically."""
    x0 = cx + r * math.cos(math.radians(a0)); y0 = cy + r * math.sin(math.radians(a0))
    x1 = cx + r * math.cos(math.radians(a1)); y1 = cy + r * math.sin(math.radians(a1))
    large = 1 if (a1 - a0) % 360 > 180 else 0
    return f"M{x0:.1f} {y0:.1f} A{r} {r} 0 {large} 1 {x1:.1f} {y1:.1f}", (x0, y0), (x1, y1)

# ---------- Cover: three-roll plate roll curling a plate into a cylinder (red top roll) ----------
cx, cy, R = 400, 236, 150
d, p0, p1 = arc_path(cx, cy, R, 215, 150)   # open cylinder, gap at upper left
# flat tail leaving the cylinder at the start point, tangent direction
tx = p0[0] + 70 * math.cos(math.radians(215 - 90)); ty = p0[1] + 70 * math.sin(math.radians(215 - 90))
cover_svg = f'''<svg viewBox="0 0 800 545" width="800" height="545" xmlns="http://www.w3.org/2000/svg">
<!-- machine side frames -->
<rect x="150" y="300" width="70" height="176" rx="8" fill="{PALE}" {S}/>
<rect x="580" y="300" width="70" height="176" rx="8" fill="{PALE}" {S}/>
<rect x="150" y="430" width="500" height="46" rx="6" fill="{STEEL}" {S}/>
<!-- the plate, rolled into a cylinder -->
<path d="{d}" fill="none" stroke="{INK}" stroke-width="34" stroke-linecap="round"/>
<path d="{d}" fill="none" stroke="{LSTEEL}" stroke-width="18" stroke-linecap="round"/>
<line x1="{p1[0]:.1f}" y1="{p1[1]:.1f}" x2="{p1[0]:.1f}" y2="{p1[1]:.1f}" stroke="{INK}" stroke-width="2"/>
<!-- top roll inside the cylinder -->
<circle cx="400" cy="326" r="44" fill="{RED}" {S}/>
<circle cx="400" cy="326" r="10" fill="{INK}"/>
<!-- two bottom rolls outside -->
<circle cx="296" cy="420" r="40" fill="{STEEL}" {S}/>
<circle cx="504" cy="420" r="40" fill="{STEEL}" {S}/>
<circle cx="296" cy="420" r="9" fill="{INK}"/><circle cx="504" cy="420" r="9" fill="{INK}"/>
<line x1="70" y1="476" x2="730" y2="476" {S}/>
</svg>'''

# ---------- Infographic 1 (early): how a three-roll plate roll works ----------
dg, q0, q1 = arc_path(190, 150, 84, 215, 145)
# flat ends: straight continuations tangent to the arc at each edge (they meet the gap as a peaked seam)
fl0 = (q0[0] + 26 * math.sin(math.radians(215)), q0[1] - 26 * math.cos(math.radians(215)))
fl1 = (q1[0] - 26 * math.sin(math.radians(145)), q1[1] + 26 * math.cos(math.radians(145)))
plate_d = f"M{fl0[0]:.1f} {fl0[1]:.1f} L{q0[0]:.1f} {q0[1]:.1f} " + dg[dg.index('A'):] + f" L{fl1[0]:.1f} {fl1[1]:.1f}"
spring_d = arc_path(170, 150, 112, -40, 40)[0]
tight_d = arc_path(190, 150, 100, 238, 302)[0]
diag_svg = f'''<svg viewBox="0 0 380 300" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Inter, sans-serif">
<text x="14" y="20" font-size="10" font-weight="800" fill="#6B7078">END VIEW, THREE-ROLL PLATE ROLL</text>
<path d="{plate_d}" fill="none" stroke="{INK}" stroke-width="10" stroke-linejoin="miter"/>
<path d="{plate_d}" fill="none" stroke="{LSTEEL}" stroke-width="4.5" stroke-linejoin="miter"/>
<path d="{spring_d}" fill="none" stroke="{RED}" stroke-width="2.2" stroke-dasharray="5 4"/>
<path d="{tight_d}" fill="none" stroke="{INK}" stroke-width="2"/>
<path d="M{190 + 100*math.cos(math.radians(238)):.1f} {150 + 100*math.sin(math.radians(238)):.1f} l-1 9 l8 -5 Z" fill="{INK}"/>
<path d="M{190 + 100*math.cos(math.radians(302)):.1f} {150 + 100*math.sin(math.radians(302)):.1f} l1 9 l-8 -5 Z" fill="{INK}"/>
<circle cx="190" cy="206" r="22" fill="{LSTEEL}" stroke="{INK}" stroke-width="3"/>
<circle cx="190" cy="206" r="5" fill="{INK}"/>
<circle cx="140" cy="250" r="20" fill="{STEEL}" stroke="{INK}" stroke-width="3"/>
<circle cx="240" cy="250" r="20" fill="{STEEL}" stroke="{INK}" stroke-width="3"/>
<circle cx="140" cy="250" r="4" fill="{INK}"/><circle cx="240" cy="250" r="4" fill="{INK}"/>
<line x1="60" y1="282" x2="320" y2="282" stroke="{STEEL}" stroke-width="2"/>
{num_marker(190, 172, 1)}{num_marker(98, 250, 2)}{num_marker(190, 34, 3)}{num_marker(78, 150, 4)}{num_marker(306, 150, 5)}
</svg>'''
steps = [
    ("Top roll", "sits inside the curve; it presses the plate down between the lower rolls"),
    ("Lower rolls", "support the plate; the rolls close in a little on each pass"),
    ("Curve tightens", "the plate passes back and forth until it reaches the drawn radius"),
    ("Flat ends", "the rolls need to grip the plate, leaving narrow unbent strips at both edges unless they are pre-bent"),
    ("Springback", "metal opens up when the load comes off, so the operator rolls slightly tighter than the target"),
]
info_roll = card("Plate rolling basics", "How a three-roll plate roll curves a plate",
    "The same principle curves angles, channels and pipe on a section roll, usually with three rolls in a pyramid.",
    f"<div class='split'><div class='fig'>{diag_svg}</div>{numbered(steps)}</div>",
    callout="Pre-bending both edges before rolling shortens the flat ends, so a cylinder closes neatly at the seam. Four-roll machines can pre-bend both edges without the plate being taken out.",
    src="Sources: FMA, The Fabricator, A plate rolling primer; AISC, Curved steel technical information. Simplified diagram, not to scale.")

# ---------- Infographic 2 (mid): how rolled sections distort ----------
def shape_round():
    return f'''<svg viewBox="0 0 200 92" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Inter, sans-serif">
<circle cx="52" cy="46" r="30" fill="{LSTEEL}" stroke="{INK}" stroke-width="5"/>
<circle cx="52" cy="46" r="21" fill="#fff" stroke="{INK}" stroke-width="2"/>
<path d="M92 46 l22 0" stroke="{INK}" stroke-width="2.5"/><path d="M112 40 l8 6 l-8 6 Z" fill="{INK}"/>
<ellipse cx="156" cy="46" rx="34" ry="25" fill="{LSTEEL}" stroke="{RED}" stroke-width="5"/>
<ellipse cx="156" cy="46" rx="25" ry="16" fill="#fff" stroke="{INK}" stroke-width="2"/>
</svg>'''

def shape_rect():
    return f'''<svg viewBox="0 0 200 92" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Inter, sans-serif">
<rect x="28" y="16" width="48" height="60" fill="{LSTEEL}" stroke="{INK}" stroke-width="5"/>
<rect x="36" y="24" width="32" height="44" fill="#fff" stroke="{INK}" stroke-width="2"/>
<path d="M92 46 l22 0" stroke="{INK}" stroke-width="2.5"/><path d="M112 40 l8 6 l-8 6 Z" fill="{INK}"/>
<path d="M138 18 L178 18 L184 74 L132 74 Z" fill="{LSTEEL}" stroke="{RED}" stroke-width="5" stroke-linejoin="round"/>
<path d="M145 26 L171 26 L175 66 L141 66 Z" fill="#fff" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>
</svg>'''

def shape_open():
    return f'''<svg viewBox="0 0 200 92" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Inter, sans-serif">
<path d="M30 16 L74 16 L74 26 L42 26 L42 66 L74 66 L74 76 L30 76 Z" fill="{LSTEEL}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>
<path d="M92 46 l22 0" stroke="{INK}" stroke-width="2.5"/><path d="M112 40 l8 6 l-8 6 Z" fill="{INK}"/>
<path d="M136 16 L180 12 L181 22 L148 26 L148 66 Q160 70 180 72 L180 80 L136 76 Z" fill="{LSTEEL}" stroke="{RED}" stroke-width="4" stroke-linejoin="round"/>
</svg>'''

def dcard(title, svg, resist, how, limit, helps):
    rows = [("How it distorts", how), ("Limit to agree", limit), ("What helps", helps)]
    r = "".join(f"<div class='k'>{k}</div><div class='v'>{v}</div>" for k, v in rows)
    return (f"<div class='gcard'><div style='padding:10px 12px 4px;background:#fff'><div style='font-size:14px;font-weight:800;color:#1C1D20'>{title}</div>"
            f"<div style='margin-top:6px'>{svg}</div><div style='margin-top:4px;font-size:10px;color:#6B7078'>Resists distortion {dots(resist)}</div></div>"
            f"<div class='in' style='border-top:1px solid #E1E4E7'>{r}</div></div>")

body2 = "<div class='cards3'>" + dcard("Round pipe and tube", shape_round(), 3,
        "Flattens towards an oval as it curves",
        "About 5 to 8% ovality",
        "A thicker wall, a larger radius, or a mandrel for tight bends") + \
    dcard("Square and rectangular tube", shape_rect(), 2,
        "Web buckling on hard-way bends, ripples on the inside face, keystoning, loss of depth",
        "About 1 to 2%",
        "A thicker wall and a larger radius; keep joints in the straight lengths") + \
    dcard("Open sections", shape_open(), 1,
        "Angles, channels and beams distort more readily than closed tubes",
        "Set by the design team",
        "State easy or hard way, flanges in or out, and the total length") + "</div>"
info_distort = card("Rolling tubes and sections", "How pipes and sections distort when rolled",
    "Before and after, in cross-section. The ratio of size to wall thickness, the radius and the process decide how much.", body2,
    callout="Any dent or twist in the original length is amplified by rolling. Agree the acceptable distortion on the drawing before the job starts.",
    src="Source: Steel Tube Institute, Minimizing Distortion in Curved HSS Members (2024): suggested limits for structural hollow sections. Simplified diagram, not to scale.")

out = save_and_render({
    "cover-metal-rolling-singapore": cover(cover_svg),
    "plate-rolling-three-roll-diagram": info_roll,
    "rolled-pipe-tube-distortion-compared": info_distort,
}, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "posts", SLUG))
print(out)
