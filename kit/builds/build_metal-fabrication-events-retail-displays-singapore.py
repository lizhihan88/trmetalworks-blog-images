import sys
import os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from tr_kit import *

SLUG = "metal-fabrication-events-retail-displays-singapore"

# ---------- Cover: metal display stand with shelves (red header) and a plinth ----------
def box(x, y, w, h, fill):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" {S}/>'

cover_svg = f'''<svg viewBox="0 0 800 545" width="800" height="545" xmlns="http://www.w3.org/2000/svg">
<!-- uprights -->
<rect x="120" y="128" width="34" height="324" rx="6" fill="{STEEL}" {S}/>
<rect x="486" y="128" width="34" height="324" rx="6" fill="{STEEL}" {S}/>
<!-- header panel (red accent, no text) -->
<rect x="104" y="62" width="432" height="72" rx="10" fill="{RED}" {S}/>
<!-- products on top shelf -->
{box(184, 172, 66, 66, PALE)}
{box(268, 150, 52, 88, LSTEEL)}
<rect x="338" y="168" width="48" height="70" rx="22" fill="{PALE}" {S}/>
{box(404, 190, 60, 48, STEEL)}
<!-- top shelf -->
<rect x="154" y="238" width="332" height="20" rx="4" fill="{LSTEEL}" {S}/>
<!-- products on middle shelf -->
{box(176, 300, 88, 50, LSTEEL)}
{box(280, 286, 56, 64, PALE)}
<rect x="352" y="292" width="40" height="58" rx="18" fill="{STEEL}" {S}/>
{box(408, 306, 58, 44, PALE)}
<!-- middle shelf -->
<rect x="154" y="350" width="332" height="20" rx="4" fill="{LSTEEL}" {S}/>
<!-- base rail and levelling feet -->
<rect x="112" y="430" width="416" height="26" rx="5" fill="{STEEL}" {S}/>
<rect x="128" y="456" width="30" height="14" rx="3" fill="{INK}"/>
<rect x="482" y="456" width="30" height="14" rx="3" fill="{INK}"/>
<!-- plinth with a product on top -->
<rect x="582" y="300" width="128" height="170" rx="8" fill="{LSTEEL}" {S}/>
<rect x="582" y="300" width="128" height="26" rx="6" fill="{PALE}" {S}/>
<path d="M618 300 L618 236 Q646 214 674 236 L674 300 Z" fill="{STEEL}" {S}/>
<line x1="70" y1="470" x2="740" y2="470" {S}/>
</svg>'''

# ---------- Infographic 1 (early): which metal suits a display ----------
metals = [
    ("Mild steel", "Heavy; needs a coating", "#3A3E44",
     "Shelving, gondolas and store fixtures that stay put and carry weight",
     "Powder coat or galvanise it, and touch up chips before rust starts"),
    ("Stainless 304", "Heavy; no coating needed", "#7D8790",
     "Counters, food displays, premium retail and high-touch rails",
     "Usually costs more; mirror finishes show fingerprints, so hairline or brushed is often chosen"),
    ("Aluminium", "About a third of steel's weight", RED,
     "Booths that travel, hanging frames and large panels two people can carry",
     "Plan joints and fixings early; powder coat it for brand colours"),
]
info_metals = card("Display materials", "Which metal suits your display?",
    "How the three fabrication metals compare for booths, stands and store fixtures.",
    cards3(metals),
    callout="If it travels, start with aluminium. If it stays put and carries weight, mild steel. If people touch it all day or food sits on it, stainless steel.",
    src="TR Metalworks guide. Weight comparison: Hydro, Facts about aluminium.")

# ---------- Infographic 2 (mid): SCDF limits for indoor event booths ----------
cells_a = "".join(f'<line x1="{x}" y1="186" x2="{x}" y2="222" stroke="{INK}" stroke-width="2"/>' for x in (111, 174, 237))
cells_b = "".join(f'<line x1="{x}" y1="252" x2="{x}" y2="288" stroke="{INK}" stroke-width="2"/>' for x in (111, 174, 237))
booth_svg = f'''<svg viewBox="0 0 380 336" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Inter, sans-serif">
<text x="14" y="16" font-size="9.5" font-weight="800" fill="#6B7078">SIDE VIEW</text>
<!-- ceiling and sprinkler head -->
<line x1="20" y1="28" x2="360" y2="28" stroke="{INK}" stroke-width="3"/>
<line x1="150" y1="28" x2="150" y2="38" stroke="{INK}" stroke-width="3"/>
<path d="M141 38 L159 38 L154 46 L146 46 Z" fill="{RED}" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/>
<!-- sprinkler clearance -->
<line x1="150" y1="50" x2="150" y2="66" stroke="#2B2E33" stroke-width="1.6"/>
<path d="M150 49 l-3.5 6 h7 Z M150 67 l-3.5 -6 h7 Z" fill="#2B2E33"/>
<text x="162" y="62" font-size="10" font-weight="800" fill="#2B2E33">≥ 0.5 m</text>
<!-- booth frame -->
<rect x="70" y="68" width="160" height="16" fill="{RED}" stroke="{INK}" stroke-width="2.5"/>
<line x1="74" y1="84" x2="74" y2="146" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>
<line x1="226" y1="84" x2="226" y2="146" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>
<rect x="104" y="112" width="92" height="34" fill="{LSTEEL}" stroke="{INK}" stroke-width="2.5"/>
<line x1="20" y1="146" x2="360" y2="146" stroke="{INK}" stroke-width="3"/>
<!-- height dimension -->
<line x1="252" y1="68" x2="252" y2="146" stroke="{STEEL}" stroke-width="2"/>
<line x1="246" y1="68" x2="258" y2="68" stroke="{STEEL}" stroke-width="2"/>
<line x1="246" y1="146" x2="258" y2="146" stroke="{STEEL}" stroke-width="2"/>
<text x="264" y="111" font-size="11" font-weight="800" fill="#2B2E33">≤ 3 m</text>
<text x="14" y="172" font-size="9.5" font-weight="800" fill="#6B7078">PLAN VIEW</text>
<!-- row A -->
<rect x="48" y="186" width="252" height="36" fill="{LSTEEL}" stroke="{INK}" stroke-width="2.5"/>
{cells_a}
<!-- passageway -->
<line x1="60" y1="237" x2="290" y2="237" stroke="{STEEL}" stroke-width="2" stroke-dasharray="6 5"/>
<text x="174" y="241" font-size="10" font-weight="800" fill="#2B2E33" text-anchor="middle" style="paint-order:stroke" stroke="#fff" stroke-width="6">passageway ≥ 1.2 m</text>
<!-- row B -->
<rect x="48" y="252" width="252" height="36" fill="{LSTEEL}" stroke="{INK}" stroke-width="2.5"/>
{cells_b}
<!-- row width (depth) dimension, right of row A -->
<line x1="316" y1="186" x2="316" y2="222" stroke="{STEEL}" stroke-width="2"/>
<line x1="310" y1="186" x2="322" y2="186" stroke="{STEEL}" stroke-width="2"/>
<line x1="310" y1="222" x2="322" y2="222" stroke="{STEEL}" stroke-width="2"/>
<text x="328" y="208" font-size="10.5" font-weight="800" fill="#2B2E33">≤ 6 m</text>
<!-- row length dimension -->
<line x1="48" y1="304" x2="300" y2="304" stroke="{STEEL}" stroke-width="2"/>
<line x1="48" y1="298" x2="48" y2="310" stroke="{STEEL}" stroke-width="2"/>
<line x1="300" y1="298" x2="300" y2="310" stroke="{STEEL}" stroke-width="2"/>
<text x="174" y="322" font-size="10.5" font-weight="800" fill="#2B2E33" text-anchor="middle">row length ≤ 15 m</text>
{num_marker(318, 106, 1)}{num_marker(28, 304, 2)}{num_marker(28, 204, 3)}{num_marker(28, 237, 4)}{num_marker(222, 57, 5)}
</svg>'''
limits = [
    ("Booth height: 3 m at most", "the height limit for booths at indoor events held under SCDF's TCOU permit"),
    ("Row length: 15 m at most", "for each row of booths"),
    ("Row width: 6 m at most", "for each row of booths"),
    ("Passageway: at least 1.2 m", "kept clear between rows of booths, so people can evacuate quickly"),
    ("Sprinkler clearance: at least 0.5 m", "below existing sprinkler heads, and 1.5 m from extinguishers, hose reels and other fire equipment"),
]
info_scdf = card("Booth rules", "SCDF limits for indoor event booths",
    "The fire safety conditions that shape a booth's metal frame at indoor events in Singapore.",
    f"<div class='split'><div class='fig'>{booth_svg}</div>{numbered(limits)}</div>",
    callout="These conditions apply to indoor events that need SCDF's Temporary Change of Use permit. Areas whose fire safety certificate already covers the event, such as exhibition halls, don't need one: check the venue's exhibitor manual instead.",
    src="Source: SCDF, Indoor Event TCOU Permit Fire Safety Conditions (updated 19 Feb 2026). Simplified diagram, not to scale.")

out = save_and_render({
    "cover-retail-display-fabrication-singapore": cover(cover_svg),
    "retail-display-metals-compared-singapore": info_metals,
    "scdf-indoor-event-booth-limits-singapore": info_scdf,
}, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "posts", SLUG))
print(out)
