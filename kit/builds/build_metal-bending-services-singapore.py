import sys
import os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from tr_kit import *

SLUG = "metal-bending-services-singapore"

# ---------- Cover: press brake punch (red) pressing a steel sheet into a V die ----------
def strip(points, w_out=30, w_in=16, fill=LSTEEL):
    d = "M" + " L".join(f"{x} {y}" for x, y in points)
    return (f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w_out}" stroke-linejoin="round" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="{fill}" stroke-width="{w_in}" stroke-linejoin="round" stroke-linecap="round"/>')

cover_svg = f'''<svg viewBox="0 0 800 545" width="800" height="545" xmlns="http://www.w3.org/2000/svg">
<!-- side frames behind -->
<rect x="150" y="40" width="62" height="436" rx="10" fill="{PALE}" {S}/>
<rect x="588" y="40" width="62" height="436" rx="10" fill="{PALE}" {S}/>
<!-- upper beam (ram) -->
<rect x="200" y="58" width="400" height="74" rx="8" fill="{STEEL}" {S}/>
<line x1="230" y1="95" x2="570" y2="95" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>
<!-- punch -->
<path d="M352 132 L448 132 L448 176 L412 318 Q400 336 388 318 L352 176 Z" fill="{RED}" {S}/>
<!-- bed and V die -->
<rect x="200" y="430" width="400" height="46" rx="6" fill="{LSTEEL}" {S}/>
<path d="M248 330 L330 330 L400 400 L470 330 L552 330 L552 430 L248 430 Z" fill="{STEEL}" {S}/>
<!-- sheet being air bent -->
{strip([(150, 205), (330, 318), (400, 352), (470, 318), (650, 205)])}
<line x1="90" y1="476" x2="710" y2="476" {S}/>
</svg>'''

# ---------- Infographic 1 (early): air bending on a press brake ----------
def sheet_path(points, w_out, w_in):
    d = "M" + " L".join(f"{x} {y}" for x, y in points)
    return (f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w_out}" stroke-linejoin="round" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="{LSTEEL}" stroke-width="{w_in}" stroke-linejoin="round" stroke-linecap="round"/>')

diag_svg = f'''<svg viewBox="0 0 380 300" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Inter, sans-serif">
<text x="16" y="20" font-size="10" font-weight="800" fill="#6B7078">SIDE VIEW, AIR BENDING</text>
<!-- punch -->
<path d="M160 30 L220 30 L220 64 L197 146 Q190 156 183 146 L160 64 Z" fill="{LSTEEL}" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>
<!-- die -->
<path d="M100 142 L150 142 L190 184 L230 142 L280 142 L280 236 L100 236 Z" fill="{STEEL}" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>
<!-- springback (dashed, right wing opens slightly) -->
<line x1="232" y1="139" x2="336" y2="106" stroke="{RED}" stroke-width="2" stroke-dasharray="5 4"/>
<!-- sheet -->
{sheet_path([(46, 92), (150, 138), (190, 156), (230, 138), (334, 92)], 10, 5)}
<text x="30" y="96" font-size="11" font-weight="800" fill="#2B2E33">t</text>
<!-- inside radius -->
<circle cx="190" cy="151" r="13" fill="rgba(215,38,30,0.10)" stroke="{RED}" stroke-width="2" stroke-dasharray="4 3"/>
<!-- die opening dimension -->
<line x1="150" y1="146" x2="150" y2="262" stroke="#6B7078" stroke-width="1.3" stroke-dasharray="3 3"/>
<line x1="230" y1="146" x2="230" y2="262" stroke="#6B7078" stroke-width="1.3" stroke-dasharray="3 3"/>
<line x1="150" y1="256" x2="230" y2="256" stroke="#2B2E33" stroke-width="2"/>
<path d="M150 256 l8 -4 v8 Z M230 256 l-8 -4 v8 Z" fill="#2B2E33"/>
<text x="240" y="260" font-size="11" font-weight="800" fill="#2B2E33">5–8 × t</text>
<text x="190" y="282" font-size="9.5" font-weight="700" fill="#6B7078" text-anchor="middle">die opening</text>
{num_marker(246, 46, 1)}{num_marker(62, 66, 2)}{num_marker(124, 256, 3)}{num_marker(230, 112, 4)}{num_marker(352, 126, 5)}
</svg>'''
steps = [
    ("Punch", "pushes the sheet into the die; in air bending, how deep it goes sets the angle"),
    ("Sheet, thickness t", "mild steel, stainless steel or aluminium, cut to a flat blank first"),
    ("V die opening", "usually 5 to 8 times t; a wider die gives a larger radius and needs less force"),
    ("Inside radius", "forms at about 16% of the die opening in cold-rolled mild steel, 20 to 22% in stainless"),
    ("Springback", "about 1° in mild steel and 1.5° in 304 stainless, so the press bends slightly past the angle"),
]
info_press = card("Press brake basics", "How air bending on a press brake works",
    "The punch presses the sheet into a V die without bottoming out. The die and the metal decide the radius.",
    f"<div class='split'><div class='fig'>{diag_svg}</div>{numbered(steps)}</div>",
    callout="Draw the inside radius you need and let the fabricator choose the die, rather than drawing a sharp corner the tooling can't make.",
    src="Sources: The Fabricator, G. Davis on bend radius and minimum flange; S. Benson on predicting the inside radius. Simplified diagram, not to scale.")

# ---------- Infographic 2 (mid): how the three metals bend ----------
rows = [
    ("Mild steel (cold rolled)", "At least 1 × t", "About 16% of the die opening", "About 1°", "Plan a finish, such as galvanising or powder coating, against rust"),
    ("Stainless steel 304 / 316", "At least 1 × t", "20 to 22% of the die opening", "About 1.5° (304)", "Needs more force; say which face is visible so a brushed finish is protected"),
    ("Aluminium", "Depends on alloy: 6061-T6 needs at least 6 × t", "Varies with alloy and temper", "Varies; your fabricator will test", "Name the alloy and temper; brittle tempers crack at tight radii"),
]
g = "<div class='grid' style='grid-template-columns: 1.15fr 1.1fr 1.15fr 0.9fr 1.6fr'>"
g += "<div class='h' style='background:#3A3E44'>Metal</div><div class='h'>Inside radius to draw</div><div class='h'>Radius in air bending</div><div class='h'>Springback</div><div class='h'>Watch out for</div>"
for i, r in enumerate(rows):
    alt = " row-alt" if i % 2 else ""
    g += f"<div class='l{alt}'>{r[0]}</div>" + "".join(f"<div class='c{alt}'>{c}</div>" for c in r[1:])
g += "</div>"
info_metals = card("Bending by material", "How mild steel, stainless and aluminium bend",
    "The same press brake, three different behaviours. t = sheet thickness.", g,
    callout="Bends across the rolling grain usually allow a tighter radius than bends along it. On tight radii, a fabricator may turn parts on the sheet so they bend across the grain.",
    src="TR Metalworks guide. Sources: The Fabricator, G. Davis on bend radius and minimum flange; S. Benson on predicting the inside radius.")

out = save_and_render({
    "cover-metal-bending-press-brake-singapore": cover(cover_svg),
    "press-brake-air-bending-diagram": info_press,
    "metal-bending-steel-stainless-aluminium-compared": info_metals,
}, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "posts", SLUG))
print(out)
