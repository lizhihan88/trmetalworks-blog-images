import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from hh_kit import *

SLUG = "digital-lock-installation-hdb-main-door"
OUT = os.path.join(HERE, "posts", SLUG)

# Cover: an HDB main door with a door closer and a digital lock. Navy outlines, cream background, one orange accent (the lever handle).
keys = "".join(
    f'<circle cx="{458 + col * 17}" cy="{262 + row * 22}" r="5.5" fill="{NAVY}"/>'
    for row in range(4) for col in range(3)
)
c = f'''<svg viewBox="0 0 800 545" width="800" height="545" xmlns="http://www.w3.org/2000/svg">
<line x1="90" y1="490" x2="710" y2="490" {S}/>
<rect x="236" y="44" width="328" height="446" fill="#FFFFFF" {S}/>
<rect x="258" y="66" width="284" height="424" fill="{PEACH}" {S}/>
<circle cx="400" cy="170" r="10" fill="{MINT}" stroke="{NAVY}" stroke-width="5"/>
<rect x="250" y="110" width="16" height="44" rx="3" fill="{LGREY}" stroke="{NAVY}" stroke-width="5"/>
<rect x="250" y="400" width="16" height="44" rx="3" fill="{LGREY}" stroke="{NAVY}" stroke-width="5"/>
<rect x="276" y="168" width="34" height="22" rx="3" fill="#FFFFFF" stroke="{NAVY}" stroke-width="4"/>
<line x1="282" y1="176" x2="304" y2="176" stroke="{NAVY}" stroke-width="3" stroke-linecap="round"/>
<line x1="282" y1="183" x2="298" y2="183" stroke="{NAVY}" stroke-width="3" stroke-linecap="round"/>
<rect x="296" y="72" width="104" height="26" rx="6" fill="{LGREY}" stroke="{NAVY}" stroke-width="6"/>
<path d="M392 85 L470 60 L530 60" fill="none" stroke="{NAVY}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
<circle cx="392" cy="85" r="7" fill="#FFFFFF" stroke="{NAVY}" stroke-width="5"/>
<rect x="440" y="214" width="70" height="210" rx="16" fill="#FFFFFF" {S}/>
<rect x="452" y="230" width="46" height="18" rx="5" fill="{MINT}" stroke="{NAVY}" stroke-width="4"/>
{keys}
<path d="M452 372 L392 372" fill="none" stroke="{ORANGE}" stroke-width="20" stroke-linecap="round"/>
<circle cx="475" cy="372" r="14" fill="{MINT}" stroke="{NAVY}" stroke-width="5"/>
<rect x="469" y="396" width="12" height="16" rx="3" fill="{NAVY}"/>
</svg>'''

# Infographic 1: labelled diagram of where to check before fitting a digital lock
def mk(x, y, n):
    return (f'<circle cx="{x}" cy="{y}" r="14" fill="{ORANGE}" stroke="{NAVY}" stroke-width="3"/>'
            f'<text x="{x}" y="{y+5}" text-anchor="middle" font-family="Inter, DejaVu Sans, sans-serif" font-size="14" font-weight="800" fill="{NAVY}">{n}</text>')
bars = "".join(f'<line x1="{x}" y1="112" x2="{x}" y2="300" stroke="{NAVY}" stroke-width="3"/>' for x in range(268, 372, 13))
pad = "".join(f'<circle cx="{196 + col * 10}" cy="{176 + row * 12}" r="3" fill="{NAVY}"/>' for row in range(4) for col in range(3))
d = f'''<svg viewBox="0 0 400 340" width="100%" xmlns="http://www.w3.org/2000/svg">
<rect x="0" y="0" width="400" height="340" fill="#FFFDF8"/>
<text x="14" y="24" font-family="Inter, DejaVu Sans, sans-serif" font-size="12" font-weight="700" fill="#4A5070">MAIN DOOR</text>
<text x="262" y="24" font-family="Inter, DejaVu Sans, sans-serif" font-size="12" font-weight="700" fill="#4A5070">GATE</text>
<line x1="10" y1="300" x2="390" y2="300" stroke="{NAVY}" stroke-width="4" stroke-linecap="round"/>
<rect x="40" y="40" width="190" height="260" fill="#FFFFFF" stroke="{NAVY}" stroke-width="4"/>
<rect x="52" y="52" width="166" height="248" fill="{PEACH}" stroke="{NAVY}" stroke-width="3"/>
<rect x="46" y="80" width="10" height="26" rx="2" fill="{LGREY}" stroke="{NAVY}" stroke-width="2.5"/>
<rect x="46" y="250" width="10" height="26" rx="2" fill="{LGREY}" stroke="{NAVY}" stroke-width="2.5"/>
<rect x="62" y="114" width="26" height="15" rx="2" fill="#FFFFFF" stroke="{NAVY}" stroke-width="2.5"/>
<line x1="66" y1="120" x2="83" y2="120" stroke="{NAVY}" stroke-width="2"/>
<line x1="66" y1="125" x2="78" y2="125" stroke="{NAVY}" stroke-width="2"/>
<rect x="76" y="56" width="60" height="14" rx="4" fill="{LGREY}" stroke="{NAVY}" stroke-width="3"/>
<path d="M132 63 L176 48 L212 48" fill="none" stroke="{NAVY}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
<rect x="186" y="150" width="40" height="118" rx="9" fill="#FFFFFF" stroke="{NAVY}" stroke-width="3.5"/>
<rect x="193" y="158" width="26" height="10" rx="3" fill="{MINT}" stroke="{NAVY}" stroke-width="2"/>
{pad}
<path d="M192 238 L160 238" fill="none" stroke="{ORANGE}" stroke-width="11" stroke-linecap="round"/>
<circle cx="206" cy="238" r="8" fill="{MINT}" stroke="{NAVY}" stroke-width="3"/>
<rect x="202" y="252" width="8" height="10" rx="2" fill="{NAVY}"/>
<rect x="260" y="104" width="118" height="196" fill="none" stroke="{NAVY}" stroke-width="4"/>
{bars}
<line x1="260" y1="200" x2="378" y2="200" stroke="{NAVY}" stroke-width="4"/>
{mk(96, 150, 1)}
<line x1="89" y1="137" x2="82" y2="130" stroke="{NAVY}" stroke-width="3"/>
{mk(112, 92, 2)}
<line x1="108" y1="78" x2="104" y2="71" stroke="{NAVY}" stroke-width="3"/>
{mk(160, 196, 3)}
<line x1="174" y1="196" x2="186" y2="196" stroke="{NAVY}" stroke-width="3"/>
{mk(160, 278, 4)}
<line x1="172" y1="271" x2="200" y2="258" stroke="{NAVY}" stroke-width="3"/>
{mk(319, 74, 5)}
<line x1="319" y1="88" x2="319" y2="104" stroke="{NAVY}" stroke-width="3"/>
</svg>'''
items = [
    ("Fire rating label", "Near the hinges, on the door or its frame. SCDF: it shows the rating, such as 30 or 60 minutes."),
    ("Door closer", "HDB: a self-closing safety device that must not be removed."),
    ("Digital lock", "SCDF: on a fire door, it must be certified for fire resistance since 1 March 2024."),
    ("Mechanical fail-safe", "SCDF: lets you open the lock if the battery dies."),
    ("Gate", "HDB: a replacement gate must keep the original width, number of panels and swing."),
]
nl = "<ol class='nl'>" + "".join(f"<li><div class='num'>{i+1}</div><div><b>{a}</b><span>{b}</span></div></li>" for i, (a, b) in enumerate(items)) + "</ol>"
i1 = card("HDB digital locks", "Where to check before you fit a digital lock",
          "HDB calls the gate a safety barrier and the main door a fire safety barrier.",
          f"<div class='split'><div class='fig'>{d}</div>{nl}</div>",
          callout="If you are not sure your main door is fire-rated, SCDF says to check with HDB.",
          src="Sources: SCDF, Digital locksets on fire-rated doors; HDB home care guide, Gate and Door; HDB renovation guidelines, building works. Simplified diagram, not to scale.")

# Infographic 2: six checks on the lock's Certificate of Conformity
checks = [
    ("Your door's fire rating", "Read the serial label near the hinges, on the door or its frame."),
    ("The CoC before you pay", "Ask the supplier for the lock's Certificate of Conformity."),
    ("Same brand and model", "They must match the CoC exactly."),
    ("Rating equal or higher", "The lock's fire rating must be at least the door's."),
    ("SS 332 or EN 1634-1", "The test standard named on the CoC."),
    ("Mechanical fail-safe", "So you can still open the lock to leave the house if the battery dies."),
]
i2 = card("HDB digital locks", "6 checks on a digital lock for a fire-rated door",
          "Since 1 March 2024, SCDF says a digital lock on a fire door must be certified for fire resistance.",
          checklist(checks),
          callout="If your fire door has an uncertified lock fitted before 1 March 2024, SCDF encourages you to replace it with a certified one.",
          src="Source: SCDF, Digital locksets on fire-rated doors, checked 25 December 2026.")

save_and_render({
    "cover-digital-lock-installation-hdb": cover(c),
    "where-to-check-hdb-main-door-digital-lock": i1,
    "fire-rated-digital-lock-checklist-hdb": i2,
}, OUT)
