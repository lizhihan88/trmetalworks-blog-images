import sys, math
import os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from tr_kit import *

SLUG = "metal-spiral-staircase-singapore"

# ---------- Cover: a metal spiral staircase round a centre column, red handrail ----------
CX, RX, K = 400, 175, 0.42          # centre x, outer tread radius, ellipse squash for the 3/4 view
RC = 15                            # column radius
N, STEP = 10, 30                   # treads, degrees per tread
A0 = 125                           # angle of the first (lowest) tread's leading edge
Y0, RISE = 408, 27                 # y of the lowest tread, rise per tread on screen
RAIL = 84                          # handrail height above each tread


def pt(r, deg, y):
    a = math.radians(deg)
    return CX + r * math.cos(a), y + r * math.sin(a) * K


treads = []
for i in range(N):
    a0 = A0 - i * STEP
    a1 = a0 - STEP + 2
    treads.append((i, a0, a1, Y0 - i * RISE))


def depth(t):
    i, a0, a1, y = t
    return math.sin(math.radians((a0 + a1) / 2))


def tread_svg(t):
    i, a0, a1, y = t
    arc = [pt(RX, a0 + (a1 - a0) * k / 10, y) for k in range(11)]
    top = " ".join(f"{x:.1f},{yy:.1f}" for x, yy in [pt(RC, a0, y)] + arc + [pt(RC, a1, y)])
    s = ""
    if depth(t) > -0.2:   # outer edge thickness, seen on the treads facing us
        th = 13
        face = " ".join(f"{x:.1f},{yy:.1f}" for x, yy in arc) + " " + " ".join(f"{x:.1f},{yy + th:.1f}" for x, yy in reversed(arc))
        s += f'<polygon points="{face}" fill="{STEEL}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
    s += f'<polygon points="{top}" fill="{LSTEEL}" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>'
    bx, by = pt(RX - 10, a0 - 4, y)
    s += f'<line x1="{bx:.1f}" y1="{by:.1f}" x2="{bx:.1f}" y2="{by - RAIL:.1f}" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
    return s


# handrail: a helix through the baluster tops, split into the part behind the column and the part in front
rail = []
for j in range(0, (N - 1) * 6 + 1):
    deg = A0 - 4 - j * STEP / 6
    x, yy = pt(RX - 10, deg, Y0 - (j / 6) * RISE - RAIL)
    rail.append((x, yy, math.sin(math.radians(deg))))
segs_back, segs_front = [], []
for p, q in zip(rail, rail[1:]):
    seg = f"M{p[0]:.1f} {p[1]:.1f} L{q[0]:.1f} {q[1]:.1f}"
    (segs_front if (p[2] + q[2]) / 2 > 0 else segs_back).append(seg)


def rail_svg(segs):
    d = " ".join(segs)
    return (f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{RED}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>')


back = sorted([t for t in treads if depth(t) <= 0], key=depth)
front = sorted([t for t in treads if depth(t) > 0], key=depth)
col_top = Y0 - (N - 1) * RISE - RAIL - 6
column = f'<rect x="{CX - RC}" y="{col_top}" width="{RC * 2}" height="{Y0 + 36 - col_top}" fill="{STEEL}" {S}/>'
column += f'<ellipse cx="{CX}" cy="{col_top}" rx="{RC}" ry="{RC * K + 2:.1f}" fill="{LSTEEL}" stroke="{INK}" stroke-width="7"/>'
floor = f'<ellipse cx="{CX}" cy="{Y0 + 40}" rx="{RX + 45}" ry="{(RX + 45) * K:.1f}" fill="{PALE}" stroke="{INK}" stroke-width="8"/>'

cover_svg = f'''<svg viewBox="0 0 800 545" width="800" height="545" xmlns="http://www.w3.org/2000/svg">
{floor}
{"".join(tread_svg(t) for t in back)}
{rail_svg(segs_back)}
{column}
{"".join(tread_svg(t) for t in front)}
{rail_svg(segs_front)}
</svg>'''

# ---------- Infographic A (early): how BCA measures a spiral staircase ----------
PX, PY, PR, PC = 112, 150, 98, 11       # plan view centre, outer radius, column radius
ML = PC + 52                             # the 500 mm measuring line (not to scale)
lines = ""
for k in range(12):
    a = math.radians(k * 30 - 90)
    lines += f'<line x1="{PX + PC * math.cos(a):.1f}" y1="{PY + PC * math.sin(a):.1f}" x2="{PX + PR * math.cos(a):.1f}" y2="{PY + PR * math.sin(a):.1f}" stroke="{INK}" stroke-width="2.5"/>'
# highlighted tread between -90 and -60 degrees (top right)
a0, a1 = math.radians(-60), math.radians(-30)
hl = (f'M{PX + PC * math.cos(a0):.1f} {PY + PC * math.sin(a0):.1f} '
      f'L{PX + PR * math.cos(a0):.1f} {PY + PR * math.sin(a0):.1f} '
      f'A{PR} {PR} 0 0 1 {PX + PR * math.cos(a1):.1f} {PY + PR * math.sin(a1):.1f} '
      f'L{PX + PC * math.cos(a1):.1f} {PY + PC * math.sin(a1):.1f} Z')
tw = (f'M{PX + ML * math.cos(a0):.1f} {PY + ML * math.sin(a0):.1f} '
      f'A{ML} {ML} 0 0 1 {PX + ML * math.cos(a1):.1f} {PY + ML * math.sin(a1):.1f}')
am = math.radians(-45)
# side view on the measuring line (right)
SX = 236
steps = "M236 262 L236 238 L270 238 L270 214 L304 214 L304 190 L338 190 L338 166 L372 166 L372 262 Z"
diag = f'''<svg viewBox="0 0 380 300" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Inter, sans-serif">
<text x="14" y="22" font-size="10" font-weight="800" fill="#6B7078">PLAN VIEW</text>
<circle cx="{PX}" cy="{PY}" r="{PR}" fill="{PALE}" stroke="{INK}" stroke-width="3"/>
<path d="{hl}" fill="{LSTEEL}" stroke="{INK}" stroke-width="2.5"/>
{lines}
<circle cx="{PX}" cy="{PY}" r="{ML}" fill="none" stroke="{RED}" stroke-width="2.5" stroke-dasharray="6 5"/>
<path d="{tw}" fill="none" stroke="{RED}" stroke-width="7" stroke-linecap="round"/>
<circle cx="{PX}" cy="{PY}" r="{PC}" fill="{STEEL}" stroke="{INK}" stroke-width="3"/>
<text x="236" y="22" font-size="10" font-weight="800" fill="#6B7078">SIDE VIEW ON THE</text>
<text x="236" y="35" font-size="10" font-weight="800" fill="#6B7078">500 MM LINE</text>
<rect x="228" y="52" width="148" height="18" fill="{LSTEEL}" stroke="{INK}" stroke-width="2.5"/>
<path d="{steps}" fill="{LSTEEL}" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>
<line x1="226" y1="262" x2="378" y2="262" stroke="{INK}" stroke-width="3"/>
<line x1="224" y1="246.5" x2="352" y2="156.1" stroke="{STEEL}" stroke-width="2" stroke-dasharray="5 4"/>
<text x="300" y="250" font-size="9" font-weight="700" fill="#6B7078">pitch line</text>
<line x1="270" y1="70" x2="270" y2="214" stroke="{STEEL}" stroke-width="2"/>
<line x1="264" y1="70" x2="276" y2="70" stroke="{STEEL}" stroke-width="2"/>
<line x1="264" y1="214" x2="276" y2="214" stroke="{STEEL}" stroke-width="2"/>
<text x="260" y="146" font-size="10.5" font-weight="800" fill="#2B2E33" text-anchor="middle" transform="rotate(-90 260 146)">≥ 2 m</text>
<line x1="338" y1="166" x2="338" y2="190" stroke="{RED}" stroke-width="4"/>
{num_marker(PX, PY - 26, 1)}
{num_marker(round(PX + ML * math.cos(math.radians(150))), round(PY + ML * math.sin(math.radians(150))), 2)}
{num_marker(round(PX + (ML + 27) * math.cos(am)), round(PY + (ML + 27) * math.sin(am)), 3)}
{num_marker(322, 176, 4)}
{num_marker(298, 112, 5)}
</svg>'''
items = [
    ("Narrow end", "the end of each tread, at the centre column"),
    ("Measuring line", "500 mm out from the narrow end; BCA measures tapered treads here"),
    ("Tread width", "at least 225 mm on that line in a residential unit"),
    ("Riser", "not more than 175 mm, and even through the flight"),
    ("Headroom", "at least 2 m above the pitch line, checked on the same 500 mm line"),
]
info_rules = card("Staircase rules", "How BCA measures a spiral staircase",
    "The tread and the headroom of a spiral are both checked on a line 500 mm out from the narrow end.",
    f"<div class='split'><div class='fig'>{diag}</div>{numbered(items)}</div>",
    callout="Houses built for the owner's own use are exempt from the tread, riser, width, landing and handrail rules. BCA lists no exemption for structural design.",
    src="Sources: BCA, Understanding the Approved Document v3.0, Clause E; BCA, Exemptions for building works in landed houses. Simplified diagram, not to scale.")

# ---------- Infographic B (mid): spiral vs straight staircase ----------
rows = [
    ("Floor space", "Sits within a circle round the centre column", "A long, straight strip of floor"),
    ("Where the tread is measured", "500 mm from the narrow end of each tapered tread", "Nosing to nosing"),
    ("Landings", "No intermediate landing needed", "An intermediate landing at least every 18 risers"),
    ("Headroom of at least 2 m", "Measured on the 500 mm line", "Measured up from the pitch line"),
    ("Example: 3,000 mm floor height, 18 risers, 225 mm treads", "About 15 treads per turn with a 100 mm column, so the 17 treads need just over one turn", "17 treads take 3,825 mm of floor"),
]
g = "<div class='grid' style='grid-template-columns: 1.05fr 1.5fr 1.35fr'>"
g += "<div class='h' style='background:#3A3E44'>Feature</div><div class='h'>Spiral staircase<small>treads round a centre column</small></div><div class='h'>Straight flight<small>treads in a line</small></div>"
for i, (a, b, c) in enumerate(rows):
    alt = " row-alt" if i % 2 else ""
    g += f"<div class='l{alt}'>{a}</div><div class='c{alt}'>{b}</div><div class='c{alt}'>{c}</div>"
g += "</div>"
info_compare = card("Spiral or straight", "Spiral vs straight metal staircase",
    "How BCA's staircase rules play out on each type, with a worked example for a 3,000 mm floor-to-floor height.", g,
    callout="The example is arithmetic, not a design. The real figures come from your own floor height and drawing.",
    src="Sources: BCA, Understanding the Approved Document v3.0, Clause E. Example figures are a TR Metalworks worked example.")

out = save_and_render({
    "cover-spiral-staircase-singapore": cover(cover_svg),
    "bca-spiral-staircase-rules-singapore": info_rules,
    "spiral-vs-straight-staircase-compared-singapore": info_compare,
}, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "posts", SLUG))
print(out)
