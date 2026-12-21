import sys, math
import os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from tr_kit import *

SLUG = "welding-services-singapore-mig-vs-tig"

# ---------- Cover: a welding torch joining two steel plates (T-joint), red sparks at the arc ----------
# base slab
base = f'''<path d="M100 400 L560 400 L660 330 L200 330 Z" fill="{LSTEEL}" {S}/>
<path d="M100 400 L560 400 L560 440 L100 440 Z" fill="{STEEL}" {S}/>
<path d="M560 400 L660 330 L660 370 L560 440 Z" fill="{STEEL}" {S}/>'''
# upright plate standing on the slab's centre line
upright = f'''<path d="M150 365 L520 365 L520 165 L150 165 Z" fill="{PALE}" {S}/>
<path d="M150 165 L520 165 L540 151 L170 151 Z" fill="{LSTEEL}" {S}/>
<path d="M520 365 L540 351 L540 151 L520 165 Z" fill="{STEEL}" {S}/>'''
# finished weld bead along the front corner, from the left end to the torch
bead = f'<line x1="162" y1="362" x2="410" y2="362" stroke="{INK}" stroke-width="26" stroke-linecap="round"/>'
bead += f'<line x1="162" y1="362" x2="410" y2="362" stroke="{STEEL}" stroke-width="13" stroke-linecap="round"/>'
for x in range(172, 404, 15):
    bead += f'<path d="M{x} 356 Q{x + 7} 368 {x + 14} 356" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'
# torch drawn along its own axis, then rotated so the nozzle points down-left at the joint
TX, TY, ANG = 428, 351, -50
torch = f'''<g transform="translate({TX} {TY}) rotate({ANG})">
<path d="M300 0 C 360 0, 380 60, 440 70" fill="none" stroke="{INK}" stroke-width="16" stroke-linecap="round"/>
<rect x="8" y="-5" width="18" height="10" rx="2" fill="{STEEL}" stroke="{INK}" stroke-width="5"/>
<path d="M24 -15 L84 -21 L84 21 L24 15 Z" fill="{LSTEEL}" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>
<rect x="84" y="-11" width="96" height="22" fill="{STEEL}" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>
<rect x="176" y="-27" width="130" height="54" rx="24" fill="#3A3E44" stroke="{INK}" stroke-width="8"/>
<line x1="206" y1="-10" x2="280" y2="-10" stroke="#6B7078" stroke-width="5" stroke-linecap="round"/>
</g>'''
# arc and sparks at the tip of the wire
ax, ay = 420, 360
sparks = ""
for ang, ln in [(180, 62), (205, 52), (230, 44), (155, 48), (130, 40), (255, 36), (320, 30), (350, 44)]:
    a = math.radians(ang)
    x1, y1 = ax + math.cos(a) * 24, ay - math.sin(a) * 24
    x2, y2 = ax + math.cos(a) * (24 + ln), ay - math.sin(a) * (24 + ln)
    sparks += f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="{RED}" stroke-width="7" stroke-linecap="round"/>'
for dx, dy, r in [(-104, -30, 5), (-86, -62, 4), (-60, 44, 5), (-112, 18, 4), (46, -48, 4), (70, 14, 4)]:
    sparks += f'<circle cx="{ax + dx}" cy="{ay + dy}" r="{r}" fill="{RED}"/>'
arc = f'<circle cx="{ax}" cy="{ay}" r="19" fill="#fff" stroke="{RED}" stroke-width="8"/>'
cover_svg = f'''<svg viewBox="0 0 800 545" width="800" height="545" xmlns="http://www.w3.org/2000/svg">
<line x1="60" y1="478" x2="740" y2="478" {S}/>
{base}
{upright}
{bead}
{sparks}
{arc}
{torch}
</svg>'''

# ---------- Infographic 1 (early): MIG vs TIG vs stick at a glance ----------
rows = [
    ("How it works", "Wire feeds through the gun and melts into the joint, under shielding gas",
     "Tungsten electrode makes the arc; the welder feeds a filler rod by hand, under argon",
     "Flux-coated rod melts into the joint; the flux leaves slag on top"),
    ("Speed", "Fast; suits long runs", "Slower; suits short runs and bench work", "Stops to change rods and chip off slag"),
    ("Thin sheet", "Can weld sheet as thin as 24 gauge", "Suits thin metal prone to burn-through or warping", "Not well suited below about 1/8 inch (around 3 mm)"),
    ("Look of the weld", "Less tidy; fine where it will be painted or coated", "Neatest, with little spatter", "Spatter and slag to clean off"),
    ("Where it suits", "Workshop: even a slight breeze can disrupt the gas", "Shop or bench work", "Site work too: arc not affected by wind, no gas bottle"),
    ("Cost per length of weld", "Lower: faster, with cheaper supplies", "Higher: slower, more prep, more experienced welder", "Cheap set-up with no gas, but rod changes take time"),
]
g = "<div class='grid' style='grid-template-columns: 1fr 1.35fr 1.35fr 1.35fr'>"
g += "<div class='h' style='background:#3A3E44'>Feature</div><div class='h'>MIG<small>wire-fed, gas-shielded</small></div><div class='h'>TIG<small>tungsten electrode, argon</small></div><div class='h'>Stick (MMA)<small>flux-coated rod</small></div>"
for i, (a, b, c, d) in enumerate(rows):
    alt = " row-alt" if i % 2 else ""
    g += f"<div class='l{alt}'>{a}</div><div class='c{alt}'>{b}</div><div class='c{alt}'>{c}</div><div class='c{alt}'>{d}</div>"
g += "</div>"
info_compare = card("Welding processes", "MIG vs TIG vs stick welding at a glance",
    "How the three common arc welding processes compare, from TWI's guides to MIG vs TIG and MIG vs stick welding.", g,
    callout="Pick the process by the job: how thick the metal is, whether the weld stays on show, and whether it is welded in the workshop or on site.",
    src="Sources: TWI, MIG vs TIG welding; TWI, MIG vs stick welding.")

# ---------- Infographic 2 (mid): heat tint on a stainless steel weld ----------
BX = 190  # weld centre line
bands = ""
for (w0, w1, col) in [(9, 27, "#6D86B5"), (27, 43, "#B98A5E"), (43, 59, "#E6CF8E")]:
    bands += f'<rect x="{BX - w1}" y="34" width="{w1 - w0}" height="132" fill="{col}" opacity="0.85"/>'
    bands += f'<rect x="{BX + w0}" y="34" width="{w1 - w0}" height="132" fill="{col}" opacity="0.85"/>'
ripples = "".join(f'<path d="M{BX - 8} {y} Q{BX} {y + 9} {BX + 8} {y}" fill="none" stroke="{INK}" stroke-width="1.6"/>' for y in range(40, 162, 10))
specks = ""
for (x, y) in [(298, 66), (322, 98), (288, 128), (330, 146)]:
    specks += f'<circle cx="{x}" cy="{y}" r="7" fill="#C98B5A" opacity="0.45"/><circle cx="{x}" cy="{y}" r="3" fill="#3A3E44"/>'
fig = f'''<svg viewBox="0 0 380 300" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Inter, sans-serif">
<text x="20" y="24" font-size="10" font-weight="800" fill="#6B7078">TOP VIEW, STAINLESS STEEL PLATE</text>
<rect x="20" y="34" width="340" height="132" fill="#E4E8EB" stroke="{INK}" stroke-width="2.5"/>
{bands}
<rect x="{BX - 9}" y="34" width="18" height="132" fill="{STEEL}" stroke="{INK}" stroke-width="2"/>
{ripples}
{specks}
<text x="20" y="200" font-size="10" font-weight="800" fill="#6B7078">CROSS-SECTION THROUGH THE WELD</text>
<rect x="20" y="222" width="340" height="44" fill="{LSTEEL}" stroke="{INK}" stroke-width="2.5"/>
<path d="M{BX - 14} 222 Q{BX} 204 {BX + 14} 222 Z" fill="{STEEL}" stroke="{INK}" stroke-width="2.5"/>
<path d="M{BX - 60} 222 L{BX - 14} 222 L{BX - 14} 236 Z" fill="{RED}" opacity="0.55" stroke="{RED}" stroke-width="1.5"/>
<path d="M{BX + 60} 222 L{BX + 14} 222 L{BX + 14} 236 Z" fill="{RED}" opacity="0.55" stroke="{RED}" stroke-width="1.5"/>
<line x1="22" y1="222.5" x2="{BX - 60}" y2="222.5" stroke="#2B6E4F" stroke-width="3"/>
<line x1="{BX + 60}" y1="222.5" x2="358" y2="222.5" stroke="#2B6E4F" stroke-width="3"/>
<text x="64" y="215" font-size="9.5" font-weight="700" fill="#2B6E4F" text-anchor="middle">passive film</text>
<line x1="{BX - 40}" y1="232" x2="{BX - 76}" y2="280" stroke="{INK}" stroke-width="1.5"/>
{num_marker(BX, 100, 1)}{num_marker(BX - 51, 76, 2)}{num_marker(BX + 51, 140, 2)}{num_marker(BX - 88, 282, 3)}{num_marker(338, 72, 4)}
</svg>'''
items = [
    ("Weld bead", "the joint itself"),
    ("Heat tint", "coloured bands beside the weld; ASSDA says these are zones where the passive film has been destroyed"),
    ("Low-chromium layer", "a wedge under the darker colours with less chromium than the rest of the steel; ASSDA says corrosion starts in these bands"),
    ("Carbon steel specks", "dust or particles from carbon steel tools; ASSDA says if they are not removed, the stainless steel will rust"),
]
info_tint = card("Stainless steel welds", "What heat tint does to a stainless steel weld",
    "The coloured bands beside a stainless steel weld mark weak spots where rust can start.",
    f"<div class='split'><div class='fig'>{fig}</div>{numbered(items)}</div>",
    callout="Ask how the welds will be cleaned. ASSDA says light grinding can remove tint that isn't too rough, and pickling (described in ASTM A380) is often a better option.",
    src="Source: ASSDA (Australian Stainless Steel Development Association), Pickling and Passivation of Stainless Steel. Simplified diagram, not to scale.")

out = save_and_render({
    "cover-welding-services-singapore": cover(cover_svg),
    "mig-vs-tig-vs-stick-welding-compared-singapore": info_compare,
    "stainless-steel-weld-heat-tint-diagram": info_tint,
}, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "posts", SLUG))
print(out)
