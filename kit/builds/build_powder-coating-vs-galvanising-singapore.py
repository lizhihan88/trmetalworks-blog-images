import sys
import os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from tr_kit import *

SLUG = "powder-coating-vs-galvanising-singapore"

# ---------- Cover: spray gun coating a galvanised gate panel; coated part in red ----------
bars = ""
for i, x in enumerate(range(128, 430, 40)):
    fill = RED if x >= 300 else LSTEEL
    bars += f'<rect x="{x}" y="150" width="16" height="260" fill="{fill}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
spray = ""
import random
random.seed(7)
for k in range(40):
    t = random.random()
    x = 524 - t * 64
    spread = 10 + t * 64
    y = 270 + (random.random() * 2 - 1) * spread
    r = 3 + random.random() * 4
    spray += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="{RED}" opacity="{0.45 + 0.5 * (1 - t):.2f}"/>'
cover_svg = f'''<svg viewBox="0 0 800 545" width="800" height="545" xmlns="http://www.w3.org/2000/svg">
<!-- gate panel frame: left part galvanised grey, right part powder coated red -->
<path d="M90 112 L300 112 L300 136 L114 136 L114 424 L300 424 L300 448 L90 448 Z" fill="{STEEL}" {S}/>
<path d="M300 112 L470 112 L470 448 L300 448 L300 424 L446 424 L446 136 L300 136 Z" fill="{RED}" {S}/>
{bars}
{spray}
<!-- powder coating gun: nozzle, barrel, rear block, angled handle, trigger, hose -->
<path d="M590 252 L550 262 L550 278 L590 288 Z" fill="{STEEL}" {S}/>
<line x1="550" y1="270" x2="532" y2="270" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>
<rect x="588" y="244" width="130" height="48" rx="14" fill="{LSTEEL}" {S}/>
<rect x="700" y="232" width="52" height="70" rx="12" fill="{STEEL}" {S}/>
<path d="M690 296 L734 296 L756 424 L712 424 Z" fill="{STEEL}" {S}/>
<path d="M684 302 Q668 336 690 360" fill="none" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>
<path d="M734 424 Q744 482 670 486 L560 486" fill="none" stroke="{INK}" stroke-width="12" stroke-linecap="round"/>
<line x1="60" y1="486" x2="740" y2="486" {S}/>
</svg>'''

# ---------- Infographic 1 (early): the three finishes as cards ----------
cards = [
    ("Zn", "Hot-dip galvanising", "#6B7580",
     "80 to 100 µm of zinc, bonded to the steel",
     "Outdoor steel where silver-grey is fine: frames, supports and hidden brackets",
     "No colour choice; needs careful preparation before powder coating"),
    ("PC", "Powder coating", RED,
     "50 to 100 µm of polyester powder, sprayed and oven-cured",
     "Colour on indoor steel and aluminium, and as the topcoat over galvanising",
     "On bare mild steel outdoors, rust starts wherever it chips"),
    ("Paint", "Wet paint system", "#3A3E44",
     "Depends on the paint system and the number of coats",
     "Site work, repairs, touch-ups and items too big for an oven or zinc bath",
     "Ask for a named paint system, not just two coats of paint"),
]
c3 = "<div class='cards3'>" + "".join(
    f"<div class='gcard'><div class='top' style='background:{bg}'><div class='g'>{g_}</div><div class='t'>{t}</div></div>"
    f"<div class='in'><div class='k'>Typical layer</div><div class='v'>{lay}</div><div class='k'>Use it for</div><div class='v'>{u}</div>"
    f"<div class='k'>Watch out</div><div class='v'>{w}</div></div></div>"
    for g_, t, bg, lay, u, w in cards) + "</div>"
info_cards = card("Steel finishes compared", "Powder coating vs galvanising vs painting",
    "Three ways to protect steel in Singapore's humid, salty air, and where each one fits.", c3,
    callout="Outdoor steel in colour: galvanise first, then powder coat. The AGA reports this duplex system can last 1.5 to 2.3 times the combined lifetimes of the two coatings.",
    src="TR Metalworks guide. Sources: American Galvanizers Association (duplex systems); Industrial Galvanizers Specifiers Manual, via the Australian Steel Institute.")

# ---------- Infographic 2 (mid): layers of a duplex coating ----------
layers = [
    # (x_start, y_top, height, fill)
    (24, 200, 70, STEEL),
    (78, 168, 32, LSTEEL),
    (132, 158, 10, "#FFFFFF"),
    (186, 134, 24, "#6B7078"),
    (240, 98, 36, RED),
]
lay_svg = ""
for x0, y0, h, f in layers:
    lay_svg += f'<rect x="{x0}" y="{y0}" width="{356 - x0}" height="{h}" fill="{f}" stroke="{INK}" stroke-width="2.5"/>'
# zinc texture
zn = "".join(f'<circle cx="{x}" cy="{180 + (i % 2) * 8}" r="1.6" fill="#8C979F"/>' for i, x in enumerate(range(86, 352, 9)))
diag_svg = f'''<svg viewBox="0 0 380 300" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Inter, sans-serif">
<text x="20" y="24" font-size="10" font-weight="800" fill="#6B7078">CROSS-SECTION, OUTDOOR STEEL</text>
{lay_svg}{zn}
<text x="300" y="246" font-size="10" font-weight="800" fill="#FFFFFF" text-anchor="middle">STEEL</text>
{num_marker(54, 236, 1)}{num_marker(105, 140, 2)}{num_marker(159, 120, 3)}{num_marker(213, 98, 4)}{num_marker(298, 66, 5)}
<line x1="105" y1="152" x2="105" y2="178" stroke="{INK}" stroke-width="1.5"/>
<line x1="159" y1="132" x2="159" y2="162" stroke="{INK}" stroke-width="1.5"/>
<line x1="213" y1="110" x2="213" y2="144" stroke="{INK}" stroke-width="1.5"/>
<line x1="298" y1="78" x2="298" y2="110" stroke="{INK}" stroke-width="1.5"/>
</svg>'''
items = [
    ("Steel", "cut, drilled and welded before coating, so no bare edges are left later"),
    ("Hot-dip galvanised zinc", "typically 80 to 100 µm, bonded to the steel"),
    ("Surface preparation", "light sweep blast or phosphate, salts rinsed off, steel pre-heated (ASTM D7803)"),
    ("Epoxy primer", "recommended under the topcoat where the air carries sea salt"),
    ("Polyester powder topcoat", "typically 50 to 100 µm, sprayed and oven-cured; degassing powders reduce pinholes"),
]
info_layers = card("Duplex system", "What goes into a duplex coating",
    "Galvanising plus powder coating, layer by layer, for outdoor steel near the sea.",
    f"<div class='split'><div class='fig'>{diag_svg}</div>{numbered(items)}</div>",
    callout="Poor adhesion and pinholes are the two main problems when powder coating galvanised steel. Ask your coater how they prepare the zinc.",
    src="Sources: American Galvanizers Association, Duplex Systems; Industrial Galvanizers Specifiers Manual, via the Australian Steel Institute. Simplified diagram, not to scale.")

out = save_and_render({
    "cover-powder-coating-galvanised-steel-singapore": cover(cover_svg),
    "powder-coating-vs-galvanising-vs-painting-compared": info_cards,
    "duplex-coating-layers-galvanised-powder-coat": info_layers,
}, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "posts", SLUG))
print(out)
