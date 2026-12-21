import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from hh_kit import *

SLUG = "hdb-ceiling-leak-who-pays"
OUT = os.path.join(HERE, "posts", SLUG)

# Cover: a ceiling with a water stain dripping into an orange pail. Navy outlines, cream background, one orange accent.
c = f'''<svg viewBox="0 0 800 545" width="800" height="545" xmlns="http://www.w3.org/2000/svg">
<rect x="70" y="40" width="660" height="70" fill="{LGREY}" {S}/>
<line x1="70" y1="110" x2="730" y2="110" {S}/>
<path d="M300 110 C300 150 340 168 380 160 C410 178 470 176 492 150 C520 150 540 132 536 110 Z" fill="{PEACH}" {S}/>
<path d="M342 132 C370 146 420 150 470 140" fill="none" stroke="{NAVY}" stroke-width="5" stroke-linecap="round" opacity="0.55"/>
<path d="M418 172 C418 172 432 190 432 202 C432 211 426 217 418 217 C410 217 404 211 404 202 C404 190 418 172 418 172 Z" fill="{MINT}" stroke="{NAVY}" stroke-width="6"/>
<path d="M418 244 C418 244 430 260 430 270 C430 278 425 283 418 283 C411 283 406 278 406 270 C406 260 418 244 418 244 Z" fill="{MINT}" stroke="{NAVY}" stroke-width="6"/>
<path d="M418 306 C418 306 428 319 428 327 C428 334 424 338 418 338 C412 338 408 334 408 327 C408 319 418 306 418 306 Z" fill="{MINT}" stroke="{NAVY}" stroke-width="6"/>
<line x1="90" y1="480" x2="710" y2="480" {S}/>
<path d="M326 392 L510 392 L490 478 L346 478 Z" fill="{ORANGE}" {S}/>
<rect x="310" y="374" width="216" height="22" rx="8" fill="{ORANGE}" {S}/>
<line x1="344" y1="420" x2="492" y2="420" stroke="{NAVY}" stroke-width="5" stroke-linecap="round"/>
</svg>'''

# Infographic 1: who pays for an HDB ceiling leak (same rows as the table in the post)
rows = [
    ("Bathroom or toilet floor of the flat above", "You and your upstairs neighbour, through a contractor you engage together", "You and your neighbour split the cost"),
    ("The roof, if you live on the top floor", "Your Town Council (the roof is common property)", "Town Council bears the full repair cost"),
    ("An external wall", "Your Town Council", "Town Council bears the full repair cost"),
    ("A second-floor flat leaking into the void deck", "The Town Council and the flat owner, together", "Split between the Town Council and the flat owner"),
    ("A new flat still under HDB's warranty", "Check with HDB first", "HDB lists a 5-year warranty on ceiling leakages, which ends if floor tiles are changed or the waterproofing is tampered with"),
]
g = "<div class='grid' style='grid-template-columns:1.2fr 1.35fr 1.45fr'>"
g += "".join(f"<div class='h'>{x}</div>" for x in ["Where the leak comes from", "Who arranges the repair", "Who pays, as HDB states it"])
for i, (a, b, cc) in enumerate(rows):
    alt = " row-alt" if i % 2 else ""
    g += f"<div class='l{alt}'>{a}</div><div class='c{alt}'>{b}</div><div class='c{alt}' style='font-weight:700;color:{NAVY}'>{cc}</div>"
g += "</div>"
i1 = card("HDB ceiling leaks", "HDB ceiling leak: who pays for the repair",
          "It depends on where the water comes from.", g,
          callout="HDB says you and your neighbour should agree on the repair method and the costs before work starts.",
          src="Sources: HDB home care guide, Ceiling Leaks; MyNiceHome by HDB, How to Maintain Your HDB Flat.")

# Infographic 2: where an HDB ceiling leak starts (labelled cross-section)
def mk(x, y, n):
    return f'<circle cx="{x}" cy="{y}" r="14" fill="{ORANGE}" stroke="{NAVY}" stroke-width="3"/><text x="{x}" y="{y+5}" text-anchor="middle" font-family="Inter, DejaVu Sans, sans-serif" font-size="14" font-weight="800" fill="{NAVY}">{n}</text>'
tiles = "".join(f'<rect x="{x}" y="128" width="38" height="12" fill="#FFFFFF" stroke="{NAVY}" stroke-width="2"/>' for x in list(range(20, 240, 40)) + [292, 332])
dots = "".join(f'<circle cx="{x}" cy="{150 + (x % 3) * 3}" r="1.6" fill="#8C93AD"/>' for x in range(26, 372, 13))
d = f'''<svg viewBox="0 0 400 340" width="100%" xmlns="http://www.w3.org/2000/svg">
<rect x="0" y="0" width="400" height="340" fill="#FFFDF8"/>
<text x="14" y="24" font-family="Inter, DejaVu Sans, sans-serif" font-size="12" font-weight="700" fill="#4A5070">FLAT ABOVE: BATHROOM FLOOR</text>
<text x="14" y="322" font-family="Inter, DejaVu Sans, sans-serif" font-size="12" font-weight="700" fill="#4A5070">YOUR FLAT</text>
<path d="M60 84 C60 70 74 62 74 62 C74 62 88 70 88 84 C88 92 82 97 74 97 C66 97 60 92 60 84 Z" fill="{MINT}" stroke="{NAVY}" stroke-width="3"/>
<path d="M130 100 C130 90 140 84 140 84 C140 84 150 90 150 100 C150 106 146 110 140 110 C134 110 130 106 130 100 Z" fill="{MINT}" stroke="{NAVY}" stroke-width="3"/>
<rect x="18" y="142" width="364" height="20" fill="#EEF0F5" stroke="{NAVY}" stroke-width="2"/>
{dots}
<rect x="18" y="162" width="364" height="6" fill="{GREEN}" stroke="{NAVY}" stroke-width="1.5"/>
<rect x="18" y="168" width="364" height="66" fill="{LGREY}" stroke="{NAVY}" stroke-width="3"/>
{tiles}
<rect x="252" y="126" width="36" height="6" rx="2" fill="{NAVY}"/>
<rect x="262" y="132" width="16" height="140" fill="#FFFFFF" stroke="{NAVY}" stroke-width="3"/>
<path d="M150 142 C158 170 140 190 156 212 C166 226 150 236 160 246" fill="none" stroke="#5B8BD0" stroke-width="4" stroke-dasharray="7 6" stroke-linecap="round"/>
<path d="M232 142 C238 170 222 194 236 216 C244 228 232 238 238 246" fill="none" stroke="#5B8BD0" stroke-width="4" stroke-dasharray="7 6" stroke-linecap="round"/>
<line x1="18" y1="234" x2="382" y2="234" stroke="{NAVY}" stroke-width="3"/>
<path d="M120 234 C120 256 160 264 196 258 C226 266 260 256 254 234 Z" fill="{PEACH}" stroke="{NAVY}" stroke-width="3"/>
<path d="M196 266 C196 266 204 277 204 283 C204 288 200 291 196 291 C192 291 188 288 188 283 C188 277 196 266 196 266 Z" fill="{MINT}" stroke="{NAVY}" stroke-width="2.5"/>
{mk(352, 108, 1)}
<line x1="352" y1="122" x2="352" y2="128" stroke="{NAVY}" stroke-width="3"/>
{mk(352, 152, 2)}
<line x1="44" y1="190" x2="44" y2="168" stroke="{NAVY}" stroke-width="3"/>
{mk(44, 204, 3)}
{mk(330, 202, 4)}
{mk(306, 108, 5)}
<line x1="294" y1="116" x2="284" y2="126" stroke="{NAVY}" stroke-width="3"/>
{mk(92, 268, 6)}
<line x1="106" y1="262" x2="122" y2="252" stroke="{NAVY}" stroke-width="3"/>
</svg>'''
items = [
    ("Floor tiles", "The upstairs bathroom floor. HDB's re-screeding method starts by removing them."),
    ("Screed", "HDB's method lays at least 20mm of new waterproof screed."),
    ("Waterproof membrane", "HDB: wear and tear of the membrane and screed usually causes ceiling leaks."),
    ("Floor slab", "Water from the flat above seeps through the slab."),
    ("Floor trap grating", "HDB's other repair methods work around the grating and fit a long-neck grating."),
    ("Your ceiling", "HDB: untreated leaks can cause mould and damage electrical items."),
]
nl = "<ol class='nl'>" + "".join(f"<li><div class='num'>{i+1}</div><div><b>{a}</b><span>{b}</span></div></li>" for i, (a, b) in enumerate(items)) + "</ol>"
i2 = card("HDB ceiling leaks", "Where an HDB ceiling leak starts",
          "Water from the bathroom above gets past worn waterproofing and seeps through the floor slab.",
          f"<div class='split'><div class='fig'>{d}</div>{nl}</div>",
          callout="The repair is done on the bathroom floor above, not on your ceiling.",
          src="Source: HDB home care guide, Ceiling Leaks. Simplified diagram, not to scale.")

save_and_render({
    "cover-hdb-ceiling-leak": cover(c),
    "hdb-ceiling-leak-who-pays": i1,
    "where-hdb-ceiling-leak-starts": i2,
}, OUT)
