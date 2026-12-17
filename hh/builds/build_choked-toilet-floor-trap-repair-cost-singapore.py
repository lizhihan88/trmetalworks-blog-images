import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from hh_kit import *

SLUG = "choked-toilet-floor-trap-repair-cost-singapore"
OUT = os.path.join(HERE, "posts", SLUG)

# Cover: toilet bowl (side view) with a plunger. Navy outlines, cream background, orange plunger cup.
c = f'''<svg viewBox="0 0 800 545" width="800" height="545" xmlns="http://www.w3.org/2000/svg">
<line x1="90" y1="470" x2="710" y2="470" {S}/>
<rect x="455" y="96" width="160" height="160" rx="12" fill="#FFFFFF" {S}/>
<rect x="440" y="80" width="190" height="26" rx="10" fill="{MINT}" {S}/>
<rect x="510" y="62" width="50" height="16" rx="5" fill="{NAVY}"/>
<path d="M300 292 L612 292 L612 336 C612 382 584 404 556 410 L562 470 L408 470 L414 424 C346 414 302 380 300 292 Z" fill="#FFFFFF" {S}/>
<rect x="282" y="262" width="346" height="34" rx="17" fill="{MINT}" {S}/>
<path d="M330 312 C344 360 392 380 452 380" fill="none" stroke="{NAVY}" stroke-width="6" stroke-linecap="round"/>
<line x1="190" y1="150" x2="190" y2="402" stroke="{NAVY}" stroke-width="14" stroke-linecap="round"/>
<rect x="176" y="132" width="28" height="22" rx="8" fill="{NAVY}"/>
<path d="M132 470 C132 426 156 402 190 402 C224 402 248 426 248 470 Z" fill="{ORANGE}" {S}/>
<path d="M352 214 C352 198 366 186 366 186 C366 186 380 198 380 214 C380 222 374 228 366 228 C358 228 352 222 352 214 Z" fill="{MINT}" stroke="{NAVY}" stroke-width="5"/>
<path d="M404 190 C404 178 414 170 414 170 C414 170 424 178 424 190 C424 196 420 200 414 200 C408 200 404 196 404 190 Z" fill="{MINT}" stroke="{NAVY}" stroke-width="5"/>
</svg>'''

# Infographic 1: which drain is choked and what to try first (same rows as the table in the post)
rows = [
    ("Toilet bowl", "Water rises or drains slowly after a flush", "Facial tissues, cotton buds, floss or tampons flushed down", "Turn off the cistern water, then plunge"),
    ("Bathroom floor trap", "Shower water pools around the grating", "Hair and solid waste caught in the trap", "Lift the grating and remove the solids"),
    ("Kitchen or yard floor trap", "Water drains slowly or the trap smells", "Grease, cooking oil and food waste", "Remove the solids, then flush the trap with water"),
    ("Branch pipe", "Water still backs up after the bowl and trap are clear", "A build-up further along the pipe", "Get a handyman or plumber to clear the pipe"),
]
g = "<div class='grid' style='grid-template-columns:1.05fr 1.25fr 1.3fr 1.3fr'>"
g += "".join(f"<div class='h'>{x}</div>" for x in ["Where", "What you notice", "Usual cause", "Try first"])
for i, (a, b, cc, d) in enumerate(rows):
    alt = " row-alt" if i % 2 else ""
    g += f"<div class='l{alt}'>{a}</div><div class='c{alt}'>{b}</div><div class='c{alt}'>{cc}</div><div class='c{alt}' style='font-weight:700;color:{NAVY}'>{d}</div>"
g += "</div>"
i1 = card("Toilet and floor trap chokes", "Which drain is choked, and what to try first",
          "Check which drain is slow before you reach for a tool.", g,
          callout="Stop flushing a choked toilet. Turn off the water to the cistern first so the bowl can't overflow, then use a plunger whose cup covers the outlet hole completely.",
          src="Sources: HDB home care guide (Floor traps, Pipes); American Standard, How to unclog a toilet. Happy Homes guide.")

# Infographic 2: who maintains which pipe in an HDB flat (labelled diagram)
def mk(x, y, n):
    return f'<circle cx="{x}" cy="{y}" r="15" fill="{ORANGE}" stroke="{NAVY}" stroke-width="3"/><text x="{x}" y="{y+5}" text-anchor="middle" font-family="Inter, DejaVu Sans, sans-serif" font-size="15" font-weight="800" fill="{NAVY}">{n}</text>'
d = f'''<svg viewBox="0 0 400 340" width="100%" xmlns="http://www.w3.org/2000/svg">
<rect x="0" y="0" width="400" height="340" fill="#FFFDF8"/>
<text x="14" y="24" font-family="Inter, DejaVu Sans, sans-serif" font-size="12" font-weight="700" fill="#4A5070">YOUR FLAT</text>
<text x="14" y="300" font-family="Inter, DejaVu Sans, sans-serif" font-size="12" font-weight="700" fill="#4A5070">FLAT BELOW</text>
<rect x="0" y="200" width="330" height="22" fill="{LGREY}" stroke="{NAVY}" stroke-width="3"/>
<rect x="318" y="0" width="34" height="340" rx="4" fill="{MINT}" stroke="{NAVY}" stroke-width="4"/>
<rect x="150" y="70" width="62" height="64" rx="6" fill="#FFFFFF" stroke="{NAVY}" stroke-width="4"/>
<path d="M96 140 L222 140 L222 158 C222 178 210 188 196 190 L198 200 L132 200 L134 188 C110 184 98 168 96 140 Z" fill="#FFFFFF" stroke="{NAVY}" stroke-width="4" stroke-linejoin="round"/>
<rect x="88" y="128" width="140" height="14" rx="7" fill="#FFFFFF" stroke="{NAVY}" stroke-width="4"/>
<rect x="246" y="194" width="44" height="8" rx="2" fill="{NAVY}"/>
<path d="M165 200 L165 252 L318 252" fill="none" stroke="{NAVY}" stroke-width="12" stroke-linejoin="round"/>
<path d="M268 202 L268 252" fill="none" stroke="{NAVY}" stroke-width="12"/>
{mk(60, 160, 1)}
{mk(268, 172, 2)}
{mk(215, 280, 3)}
{mk(372, 110, 4)}
<line x1="75" y1="160" x2="94" y2="160" stroke="{NAVY}" stroke-width="3"/>
<line x1="215" y1="265" x2="215" y2="256" stroke="{NAVY}" stroke-width="3"/>
<line x1="357" y1="110" x2="352" y2="110" stroke="{NAVY}" stroke-width="3"/>
</svg>'''
items = [
    ("Toilet bowl", "Inside your flat. Stop flushing and plunge, or get it cleared."),
    ("Floor trap", "Inside your flat. HDB says remove the solid matter or grease causing the choke."),
    ("Sanitary branch pipe", "HDB: you maintain the sanitary branch pipes in your flat."),
    ("Main sanitary pipe", "HDB: the Town Council is responsible for the main sanitary pipes."),
]
nl = "<ol class='nl'>" + "".join(f"<li><div class='num'>{i+1}</div><div><b>{a}</b><span>{b}</span></div></li>" for i, (a, b) in enumerate(items)) + "</ol>"
i2 = card("HDB flats", "Who looks after which pipe in an HDB flat",
          "A choke in your bowl, floor trap or branch pipe is yours to clear. The main pipe is the Town Council's.",
          f"<div class='split'><div class='fig'>{d}</div>{nl}</div>",
          callout="If the person clearing the choke finds it in a main sanitary pipe, call your Town Council.",
          src="Source: HDB home care guide, Pipes. Simplified diagram, not to scale.")

save_and_render({
    "cover-toilet-bowl-choke-singapore": cover(c),
    "toilet-bowl-floor-trap-choke-what-to-try-first": i1,
    "hdb-choke-who-maintains-which-pipe": i2,
}, OUT)
