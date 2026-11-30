import sys
import os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from tr_kit import *

# ---------- Cover: three laser-cut screen panels with a continuous pattern, laser head cutting the last hole ----------
panels_x = [120, 288, 456]
PW, PT, PB = 156, 150, 440          # panel width, top, bottom
holes = ""
for row, y in enumerate(range(PT + 34, PB - 20, 44)):
    off = 0 if row % 2 == 0 else 26
    for x in range(panels_x[0] + 30 + off, panels_x[-1] + PW - 20, 52):
        # keep holes inside a panel, with a margin from its edges
        inside = any(px + 24 <= x - 14 and x + 14 <= px + PW - 24 for px in panels_x)
        if not inside or (row == 1 and abs(x - 540) < 30):
            continue
        if (row + (x // 52)) % 2 == 0:
            holes += f'<circle cx="{x}" cy="{y}" r="13" fill="#fff" stroke="{INK}" stroke-width="5"/>'
        else:
            holes += f'<rect x="{x-11}" y="{y-11}" width="22" height="22" rx="4" transform="rotate(45 {x} {y})" fill="#fff" stroke="{INK}" stroke-width="5"/>'
panels = "".join(f'<rect x="{px}" y="{PT}" width="{PW}" height="{PB-PT}" rx="6" fill="{LSTEEL}" {S}/>' for px in panels_x)
feet = "".join(f'<rect x="{px+18}" y="{PB}" width="22" height="30" fill="{STEEL}" stroke="{INK}" stroke-width="7"/><rect x="{px+PW-40}" y="{PB}" width="22" height="30" fill="{STEEL}" stroke="{INK}" stroke-width="7"/>' for px in panels_x)
cover_svg = f'''<svg viewBox="0 0 800 545" width="800" height="545" xmlns="http://www.w3.org/2000/svg">
<line x1="70" y1="470" x2="730" y2="470" {S}/>
{panels}
{holes}
{feet}
<line x1="470" y1="56" x2="700" y2="56" stroke="{STEEL}" stroke-width="16" stroke-linecap="round"/>
<line x1="470" y1="56" x2="700" y2="56" stroke="{INK}" stroke-width="5" stroke-linecap="round" opacity="0.35"/>
<rect x="508" y="40" width="64" height="70" rx="8" fill="{STEEL}" {S}/>
<path d="M518 110 L562 110 L548 140 L532 140 Z" fill="{PALE}" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>
<line x1="540" y1="142" x2="540" y2="208" stroke="{RED}" stroke-width="6" stroke-linecap="round"/>
<circle cx="540" cy="228" r="16" fill="none" stroke="{RED}" stroke-width="6" stroke-dasharray="9 7"/>
<circle cx="540" cy="212" r="7" fill="{RED}"/>
<circle cx="540" cy="212" r="14" fill="none" stroke="{RED}" stroke-width="3" opacity="0.45"/>
</svg>'''

# ---------- Infographic 1: how open should the pattern be? (three cards) ----------
def swatch(r, s, bg):
    h = ""
    for j, y in enumerate(range(int(7 + r), int(64 - r) + 1, s)):
        off = 0 if j % 2 == 0 else s / 2
        x = 7 + r + off
        while x + r <= 199:
            h += f'<circle cx="{x:.1f}" cy="{y}" r="{r}" fill="{bg}"/>'
            x += s
    return f'<svg viewBox="0 0 206 70" width="100%" height="58" xmlns="http://www.w3.org/2000/svg"><rect x="2" y="2" width="202" height="66" rx="5" fill="{LSTEEL}" stroke="#fff" stroke-width="2"/>{h}</svg>'

def top(r, s, bg, word):
    return f"<div style='font-size:18px;margin-bottom:6px'>{word}</div>{swatch(r, s, bg)}"

open_cards = [
    (top(3.5, 15, "#2B2E33", "Dense pattern"), "Small openings, less cut away", "#2B2E33",
     "Privacy screens facing neighbours or the road; covers for bin points and service areas.",
     "Less light and breeze. At night, with lights on inside, people outside can see in more easily."),
    (top(6, 18, "#5F6770", "Balanced pattern"), "Medium openings", "#5F6770",
     "Room dividers, gate and fence infill, balcony screens.",
     "As a safety barrier, no opening may pass a 100 mm sphere, and cut-outs over 50 × 30 mm count as toeholds."),
    (top(8, 20, "#D7261E", "Open pattern"), "Large openings, more cut away", "#D7261E",
     "Feature walls, shading, and screens around air-con condensers that need airflow.",
     "Little privacy. Thin bridges between big holes can warp: keep them at least as wide as the sheet is thick."),
]
info_open = card("Pattern open area", "How open should a laser-cut screen pattern be?",
    "The share of the sheet that is cut away decides privacy, light and airflow. Pick the pattern for the job the screen has to do.",
    cards3(open_cards),
    callout="Ask for a full-size print or a sample piece before the whole job is cut. A pattern that looks right on screen can read very differently across a room or a road.",
    src="TR Metalworks guide. Barrier figures: BCA, Understanding the Approved Document v3.0, Clause H. Swatches are illustrative.")

# ---------- Infographic 2: when a laser-cut screen guards a drop (BCA Clause H) ----------
dim = f'stroke="{STEEL}" stroke-width="2"'
def mk(cx, cy, k):
    return f'<circle cx="{cx}" cy="{cy}" r="14.5" fill="#fff"/>' + num_marker(cx, cy, k)
FL, TOP = 250, 74            # floor level and barrier top (y)
ph = ""
for j, y in enumerate(range(102, 230, 22)):
    off = 0 if j % 2 == 0 else 11
    for x in range(98 + off, 262, 22):
        if 182 <= x <= 214 and 196 <= y <= 220:
            continue
        ph += f'<circle cx="{x}" cy="{y}" r="5.5" fill="#fff" stroke="{INK}" stroke-width="1.6"/>'
barrier_svg = f'''<svg viewBox="0 0 380 300" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Inter, sans-serif">
<rect x="20" y="{FL}" width="262" height="22" fill="{LSTEEL}" stroke="{INK}" stroke-width="3"/>
<line x1="282" y1="{FL+22}" x2="282" y2="298" stroke="{STEEL}" stroke-width="2" stroke-dasharray="4 4"/>
<text x="274" y="292" font-size="10" font-weight="700" fill="#6B7078" text-anchor="end">drop of 1.0 m or more</text>
<rect x="84" y="{TOP+6}" width="188" height="{FL-TOP-6}" fill="{LSTEEL}" stroke="{INK}" stroke-width="2.5"/>
{ph}
<rect x="85" y="{FL-14}" width="186" height="13" fill="{RED}" opacity="0.85"/>
<rect x="186" y="204" width="24" height="15" rx="2" fill="#fff" stroke="{RED}" stroke-width="2.5"/>
<line x1="84" y1="{FL}" x2="84" y2="{TOP}" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>
<line x1="272" y1="{FL}" x2="272" y2="{TOP}" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>
<line x1="78" y1="{TOP}" x2="278" y2="{TOP}" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>
<circle cx="131" cy="146" r="11" fill="rgba(215,38,30,0.18)" stroke="{RED}" stroke-width="2.5" stroke-dasharray="4 3"/>
<line x1="52" y1="{FL}" x2="52" y2="{TOP}" {dim}/><line x1="46" y1="{TOP}" x2="58" y2="{TOP}" {dim}/><line x1="46" y1="{FL}" x2="58" y2="{FL}" {dim}/>
<text x="42" y="{(FL+TOP)//2+4}" font-size="11" font-weight="800" fill="#2B2E33" text-anchor="middle" transform="rotate(-90 42 {(FL+TOP)//2})">≥ 1.0 m</text>
<line x1="304" y1="211" x2="304" y2="{TOP}" {dim}/><line x1="298" y1="{TOP}" x2="310" y2="{TOP}" {dim}/><line x1="298" y1="211" x2="310" y2="211" {dim}/>
<line x1="212" y1="211" x2="296" y2="211" stroke="{STEEL}" stroke-width="1.5" stroke-dasharray="3 3"/>
<text x="320" y="{(211+TOP)//2+4}" font-size="10.5" font-weight="800" fill="#2B2E33" text-anchor="middle" transform="rotate(-90 320 {(211+TOP)//2})">≥ 850 mm</text>
<text x="350" y="216" font-size="9.5" font-weight="700" fill="#4A4E55" text-anchor="middle">toehold</text>
{mk(178, 54, 1)}{mk(104, 124, 2)}{mk(150, 243, 3)}{mk(228, 194, 4)}{mk(346, 100, 5)}
</svg>'''
rules = [
    ("Barrier needed at a 1.0 m drop", "where the floor drops 1.0 m or more; the barrier must be at least 1.0 m high"),
    ("No opening a 100 mm sphere can pass", "in non-industrial buildings (150 mm in industrial buildings)"),
    ("Bottom 75 mm closed", "no gap from the finished floor up to 75 mm"),
    ("Big cut-outs are toeholds", "a perforation wider than 50 mm and taller than 30 mm; climbable if within 600 mm of the floor, a step or another toehold"),
    ("850 mm above the last toehold", "the top must be at least 850 mm above the last climbable toehold, where that is higher than 1.0 m"),
]
info_barrier = card("Screens as safety barriers", "When a laser-cut screen guards a drop",
    "BCA's safety barrier rules that matter most for patterned balcony and staircase infill panels.",
    f"<div class='split'><div class='fig'>{barrier_svg}</div>{numbered(rules)}</div>",
    callout="A pattern can pass the 100 mm sphere test and still fail on toeholds. Houses built for the owner's own use are exempt from the height, gap and climbing rules; condos, shophouses and commercial buildings are not. Confirm with your QP.",
    src="Source: BCA, Understanding the Approved Document v3.0 (Approved Document v7.06), Clause H, Safety from Falling. Simplified diagram, not to scale.")

out = save_and_render({
    "cover-laser-cut-decorative-screen-singapore": cover(cover_svg),
    "laser-cut-screen-pattern-open-area-singapore": info_open,
    "laser-cut-screen-safety-barrier-rules-singapore": info_barrier,
}, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "posts", "laser-cut-decorative-screens-feature-walls"))
print(out)
