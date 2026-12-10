import sys
import os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from tr_kit import *

SLUG = "auto-gate-ready-metal-gate-singapore"

# ---------- Cover: sliding gate on its track, motor box beside it, red warning lamp ----------
bars = ""
for x in range(292, 640, 42):
    bars += f'<line x1="{x}" y1="186" x2="{x}" y2="372" stroke="{INK}" stroke-width="12" stroke-linecap="round"/>'
    bars += f'<line x1="{x}" y1="186" x2="{x}" y2="372" stroke="{LSTEEL}" stroke-width="4" stroke-linecap="round"/>'
teeth = "".join(f'<rect x="{x}" y="384" width="10" height="10" fill="{STEEL}" stroke="{INK}" stroke-width="3"/>' for x in range(262, 650, 22))
cover_svg = f'''<svg viewBox="0 0 800 545" width="800" height="545" xmlns="http://www.w3.org/2000/svg">
<!-- guide post (left) and catcher post (right) -->
<rect x="86" y="150" width="44" height="320" rx="4" fill="{STEEL}" {S}/>
<rect x="78" y="136" width="60" height="20" rx="4" fill="{LSTEEL}" {S}/>
<rect x="676" y="150" width="44" height="320" rx="4" fill="{STEEL}" {S}/>
<rect x="668" y="136" width="60" height="20" rx="4" fill="{LSTEEL}" {S}/>
<!-- gate leaf -->
<rect x="262" y="166" width="388" height="226" rx="6" fill="none" stroke="{INK}" stroke-width="30" stroke-linejoin="round"/>
<rect x="262" y="166" width="388" height="226" rx="6" fill="none" stroke="{LSTEEL}" stroke-width="14" stroke-linejoin="round"/>
{bars}
<!-- gear rack -->
<rect x="262" y="392" width="388" height="10" fill="{STEEL}" stroke="{INK}" stroke-width="4"/>
{teeth}
<!-- wheels and track -->
<circle cx="320" cy="436" r="22" fill="{STEEL}" stroke="{INK}" stroke-width="8"/>
<circle cx="592" cy="436" r="22" fill="{STEEL}" stroke="{INK}" stroke-width="8"/>
<circle cx="320" cy="436" r="6" fill="{INK}"/><circle cx="592" cy="436" r="6" fill="{INK}"/>
<rect x="60" y="460" width="680" height="16" rx="3" fill="{LSTEEL}" {S}/>
<!-- motor box with warning lamp -->
<rect x="158" y="392" width="82" height="68" rx="8" fill="{LSTEEL}" {S}/>
<line x1="176" y1="416" x2="222" y2="416" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>
<path d="M180 392 L180 372 Q199 350 218 372 L218 392 Z" fill="{RED}" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>
<line x1="166" y1="354" x2="156" y2="346" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>
<line x1="232" y1="354" x2="242" y2="346" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>
<line x1="199" y1="338" x2="199" y2="326" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>
<line x1="40" y1="476" x2="760" y2="476" {S}/>
</svg>'''

# ---------- Infographic 1 (early): swing vs sliding, plan views ----------
def plan_swing():
    return f'''<svg viewBox="0 0 330 190" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Inter, sans-serif">
<rect x="0" y="150" width="330" height="40" fill="{PALE}"/>
<text x="298" y="176" font-size="10.5" font-weight="800" fill="#6B7078" text-anchor="middle" letter-spacing="1">ROAD</text>
<text x="165" y="22" font-size="10.5" font-weight="800" fill="#6B7078" text-anchor="middle" letter-spacing="1">YOUR COMPOUND</text>
<line x1="10" y1="140" x2="78" y2="140" stroke="{INK}" stroke-width="8"/>
<line x1="252" y1="140" x2="320" y2="140" stroke="{INK}" stroke-width="8"/>
<rect x="74" y="130" width="18" height="20" fill="{STEEL}" stroke="{INK}" stroke-width="2.5"/>
<rect x="238" y="130" width="18" height="20" fill="{STEEL}" stroke="{INK}" stroke-width="2.5"/>
<path d="M92 140 A73 73 0 0 1 165 67" fill="none" stroke="{STEEL}" stroke-width="2" stroke-dasharray="5 4"/>
<path d="M238 140 A73 73 0 0 0 165 67" fill="none" stroke="{STEEL}" stroke-width="2" stroke-dasharray="5 4"/>
<line x1="92" y1="140" x2="128" y2="76" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>
<line x1="238" y1="140" x2="202" y2="76" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>
<path d="M150 70 l12 -3 l-6 11 Z" fill="{INK}"/>
<path d="M180 70 l-12 -3 l6 11 Z" fill="{INK}"/>
<path d="M92 152 A40 40 0 0 0 128 186" fill="none" stroke="{RED}" stroke-width="2.5" stroke-dasharray="5 4"/>
<line x1="142" y1="160" x2="154" y2="172" stroke="{RED}" stroke-width="3"/><line x1="154" y1="160" x2="142" y2="172" stroke="{RED}" stroke-width="3"/>
<text x="162" y="170" font-size="9.5" font-weight="800" fill="#C1211A">no outward swing</text>
</svg>'''

def plan_sliding():
    return f'''<svg viewBox="0 0 330 190" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Inter, sans-serif">
<rect x="0" y="150" width="330" height="40" fill="{PALE}"/>
<text x="165" y="176" font-size="10.5" font-weight="800" fill="#6B7078" text-anchor="middle" letter-spacing="1">ROAD</text>
<text x="165" y="22" font-size="10.5" font-weight="800" fill="#6B7078" text-anchor="middle" letter-spacing="1">YOUR COMPOUND</text>
<line x1="6" y1="140" x2="160" y2="140" stroke="{INK}" stroke-width="8"/>
<line x1="296" y1="140" x2="324" y2="140" stroke="{INK}" stroke-width="8"/>
<rect x="152" y="130" width="18" height="20" fill="{STEEL}" stroke="{INK}" stroke-width="2.5"/>
<rect x="282" y="130" width="18" height="20" fill="{STEEL}" stroke="{INK}" stroke-width="2.5"/>
<line x1="170" y1="128" x2="282" y2="128" stroke="{STEEL}" stroke-width="2" stroke-dasharray="5 4"/>
<line x1="34" y1="126" x2="170" y2="126" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>
<line x1="34" y1="126" x2="170" y2="126" stroke="{LSTEEL}" stroke-width="3" stroke-linecap="round"/>
<path d="M226 110 l14 6 l-14 6 Z" fill="{INK}"/><line x1="196" y1="116" x2="228" y2="116" stroke="{INK}" stroke-width="3"/>
<rect x="100" y="98" width="26" height="18" rx="3" fill="{RED}" stroke="{INK}" stroke-width="2.5"/>
<text x="113" y="90" font-size="9" font-weight="700" fill="#4A4E55" text-anchor="middle">motor</text>
<line x1="34" y1="60" x2="170" y2="60" stroke="{INK}" stroke-width="1.5"/>
<line x1="34" y1="54" x2="34" y2="66" stroke="{INK}" stroke-width="1.5"/><line x1="170" y1="54" x2="170" y2="66" stroke="{INK}" stroke-width="1.5"/>
<text x="102" y="50" font-size="9.5" font-weight="800" fill="#2B2E33" text-anchor="middle">clear run ≥ gate length</text>
<text x="226" y="98" font-size="9.5" font-weight="700" fill="#4A4E55" text-anchor="middle">closes</text>
</svg>'''

def panel(title, svg, rows):
    r = "".join(f"<div style='display:flex;gap:8px;margin-top:7px'><div style='flex:0 0 96px;font-size:10px;font-weight:800;letter-spacing:.6px;text-transform:uppercase;color:#8A9097;padding-top:1px'>{k}</div><div style='font-size:11.5px;color:#33363B;line-height:1.38'>{v}</div></div>" for k, v in rows)
    return f"<div class='panel'><h3>{title}</h3><div style='margin-top:8px;background:#fff'>{svg}</div>{r}</div>"

swing_rows = [
    ("Space", "Clear space inside the boundary for the leaves to swing through"),
    ("Weight on", "Hinges and the posts or pillars they are fixed to"),
    ("Operators", "Arm or ram operators on the pillar, or underground motors at the hinge"),
    ("Design out", "Crushing at the hinge side and at the closing edge"),
]
slide_rows = [
    ("Space", "A clear run beside the opening at least as long as the gate"),
    ("Weight on", "Wheels on a bottom track, held upright by top guides"),
    ("Operators", "A motor beside the gate driving a gear rack fixed to the gate"),
    ("Design out", "Toppling or over-travel if guides or stoppers fail; shearing against fixed parts"),
]
body1 = f"<div class='panels'>{panel('Swing gate', plan_swing(), swing_rows)}{panel('Sliding gate', plan_sliding(), slide_rows)}</div>"
info_types = card("Auto gate types", "Swing or sliding: which gate suits a motor?",
    "Plan views of a landed-home driveway gate. Both types can be automated; space and the driveway usually decide.", body1,
    callout="LTA's quick guide on access arrangements for residential developments: all gates, pedestrian and vehicular, shall not swing outwards. Plan a swing gate to open into your compound.",
    src="TR Metalworks guide. Sources: LTA, Quick Guide: Access Arrangements for Residential Developments (2020); UK HSE, Ensuring powered doors and gates are safe. Simplified diagram, not to scale.")

# ---------- Infographic 2 (mid): safety parts on a motorised sliding gate ----------
gb = "".join(f'<line x1="{x}" y1="102" x2="{x}" y2="206" stroke="{INK}" stroke-width="4"/>' for x in range(118, 262, 20))
rack = "".join(f'<rect x="{x}" y="214" width="5" height="5" fill="{STEEL}" stroke="{INK}" stroke-width="1"/>' for x in range(96, 270, 11))
gate_svg = f'''<svg viewBox="0 0 380 300" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Inter, sans-serif">
<text x="14" y="20" font-size="10" font-weight="800" fill="#6B7078">ELEVATION, GATE ALMOST CLOSED</text>
<rect x="56" y="60" width="18" height="186" fill="{STEEL}" stroke="{INK}" stroke-width="2.5"/>
<rect x="306" y="60" width="22" height="186" fill="{STEEL}" stroke="{INK}" stroke-width="2.5"/>
<path d="M306 112 L292 112 L292 196 L306 196" fill="none" stroke="{INK}" stroke-width="3"/>
<circle cx="84" cy="88" r="6" fill="{LSTEEL}" stroke="{INK}" stroke-width="2"/>
<circle cx="104" cy="88" r="6" fill="{LSTEEL}" stroke="{INK}" stroke-width="2"/>
<line x1="74" y1="88" x2="108" y2="88" stroke="{INK}" stroke-width="2"/>
<rect x="92" y="96" width="186" height="118" fill="none" stroke="{INK}" stroke-width="9"/>
<rect x="92" y="96" width="186" height="118" fill="none" stroke="{LSTEEL}" stroke-width="3.5"/>
{gb}
<rect x="276" y="98" width="8" height="114" fill="{RED}" stroke="{INK}" stroke-width="1.5"/>
<rect x="92" y="214" width="186" height="6" fill="{STEEL}" stroke="{INK}" stroke-width="1.5"/>
{rack}
<circle cx="168" cy="236" r="10" fill="{STEEL}" stroke="{INK}" stroke-width="2.5"/>
<circle cx="252" cy="236" r="10" fill="{STEEL}" stroke="{INK}" stroke-width="2.5"/>
<rect x="20" y="246" width="340" height="8" fill="{LSTEEL}" stroke="{INK}" stroke-width="2"/>
<rect x="24" y="232" width="12" height="14" fill="{INK}"/>
<rect x="290" y="232" width="12" height="14" fill="{INK}"/>
<rect x="98" y="218" width="44" height="28" rx="4" fill="{LSTEEL}" stroke="{INK}" stroke-width="2.5"/>
<line x1="106" y1="228" x2="134" y2="228" stroke="{INK}" stroke-width="2"/>
<line x1="14" y1="258" x2="366" y2="258" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>
{num_marker(94, 66, 1)}{num_marker(344, 154, 2)}{num_marker(30, 278, 3)}{num_marker(296, 278, 3)}{num_marker(210, 278, 4)}{num_marker(210, 233, 5)}{num_marker(120, 278, 6)}{num_marker(262, 80, 7)}
</svg>'''
parts = [
    ("Top guides", "keep the leaf upright; sized so it can't topple if it derails"),
    ("Catcher post", "receives the closing end; no shear gap against the leaf"),
    ("End stoppers", "at both ends of travel, so the gate can't run past its supports"),
    ("Track and wheels", "straight and level; keep the track clear of debris"),
    ("Gear rack", "fixed to the gate where the operator's instructions say"),
    ("Standalone motor housing", "must not double as a stopper or guide"),
    ("Safety edge", "pressure-sensitive edge on the closing edge"),
]
info_parts = card("Sliding gate safety", "What keeps a motorised sliding gate safe",
    "Singapore's 2026 gate circular followed three fatal sliding-gate toppling accidents. These are the parts that matter.",
    f"<div class='split'><div class='fig'>{gate_svg}</div>{numbered(parts)}</div>",
    callout="MOM: before handover, the installer pushes the gate against a 400 mm cube in its path and twice into its end position, then checks it stays on its track and guides.",
    src="Sources: MOM circular MOM/OSHD/2026-01, Updated safety considerations in gate design, operation and maintenance (Jan 2026); UK HSE on powered gates (safety edge). Simplified diagram, not to scale.")

out = save_and_render({
    "cover-auto-gate-singapore": cover(cover_svg),
    "swing-vs-sliding-auto-gate-singapore": info_types,
    "sliding-auto-gate-safety-parts-singapore": info_parts,
}, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "posts", SLUG))
print(out)
