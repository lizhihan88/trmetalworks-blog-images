import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from hh_kit import *

SLUG = "aircon-not-cold-causes"
OUT = os.path.join(HERE, "posts", SLUG)

# Cover: wall-mounted aircon with a thermometer. Navy outlines, cream background, orange thermometer.
c = f'''<svg viewBox="0 0 800 545" width="800" height="545" xmlns="http://www.w3.org/2000/svg">
<rect x="110" y="110" width="440" height="150" rx="30" fill="#FFFFFF" {S}/>
<path d="M140 222 L520 222" stroke="{NAVY}" stroke-width="7" stroke-linecap="round"/>
<path d="M150 246 C250 262 410 262 510 246" fill="none" stroke="{NAVY}" stroke-width="7" stroke-linecap="round"/>
<circle cx="500" cy="160" r="9" fill="{NAVY}"/>
<rect x="150" y="150" width="120" height="14" rx="7" fill="{MINT}" stroke="{NAVY}" stroke-width="5"/>
<path d="M190 300 C175 330 205 350 190 380 C175 410 205 430 190 460" fill="none" stroke="{NAVY}" stroke-width="8" stroke-linecap="round"/>
<path d="M330 300 C315 330 345 350 330 380 C315 410 345 430 330 460" fill="none" stroke="{NAVY}" stroke-width="8" stroke-linecap="round"/>
<path d="M470 300 C455 330 485 350 470 380 C455 410 485 430 470 460" fill="none" stroke="{NAVY}" stroke-width="8" stroke-linecap="round"/>
<rect x="618" y="96" width="56" height="300" rx="28" fill="#FFFFFF" {S}/>
<rect x="636" y="190" width="20" height="200" rx="6" fill="{ORANGE}"/>
<circle cx="646" cy="420" r="46" fill="{ORANGE}" {S}/>
<line x1="674" y1="150" x2="700" y2="150" stroke="{NAVY}" stroke-width="6" stroke-linecap="round"/>
<line x1="674" y1="200" x2="700" y2="200" stroke="{NAVY}" stroke-width="6" stroke-linecap="round"/>
<line x1="674" y1="250" x2="700" y2="250" stroke="{NAVY}" stroke-width="6" stroke-linecap="round"/>
<line x1="674" y1="300" x2="700" y2="300" stroke="{NAVY}" stroke-width="6" stroke-linecap="round"/>
</svg>'''

# Infographic 1: the 9 causes, in the order the post checks them
causes = [
    ("Wrong mode", "Press Mode and select Cool, not Fan.", True),
    ("Temperature set too high", "Set it below the room temperature.", True),
    ("Dirty air filter", "Clean it. Panasonic suggests every two weeks.", True),
    ("Doors or windows open", "Close them while the aircon runs.", True),
    ("Outdoor unit blocked", "Clear anything covering or crowding it.", True),
    ("Room too big for the unit", "Ask a technician if the capacity suits the room.", False),
    ("Servicing overdue", "Panasonic suggests quarterly servicing for daily use.", False),
    ("Refrigerant leak", "Warm air or ice on the pipes. Fix the leak first.", False),
    ("Installation problem", "Pipe longer than the maximum allowed cuts cooling.", False),
]
def tag(you):
    if you:
        return f"<em style='display:inline-block;margin-top:5px;font-style:normal;font-size:9.5px;font-weight:800;letter-spacing:.6px;text-transform:uppercase;color:#fff;background:{GREEN};padding:2px 7px;border-radius:999px'>Check yourself</em>"
    return f"<em style='display:inline-block;margin-top:5px;font-style:normal;font-size:9.5px;font-weight:800;letter-spacing:.6px;text-transform:uppercase;color:{NAVY};background:{ORANGE};padding:2px 7px;border-radius:999px'>Technician</em>"
grid = "<div class='checks' style='grid-template-columns:1fr 1fr 1fr'>" + "".join(
    f"<div class='chk'><div class='box' style='background:{NAVY}'>{i+1}</div><div><b>{a}</b><span>{b}</span>{tag(y)}</div></div>"
    for i, (a, b, y) in enumerate(causes)) + "</div>"
i1 = card("Aircon not cold", "9 causes to rule out, in this order",
          "Start with the five you can check yourself. None of them needs tools.", grid,
          callout="Carrier says refrigerant runs in a sealed system and isn't normally used up. Ask why the gas is low before you pay for a top-up.",
          src="Sources: Samsung Singapore support; Panasonic Singapore; Carrier. Happy Homes guide.")

# Infographic 2: split aircon diagram with numbered check points
def mk(x, y, n):
    return f'<circle cx="{x}" cy="{y}" r="14" fill="{ORANGE}" stroke="{NAVY}" stroke-width="3"/><text x="{x}" y="{y+5}" text-anchor="middle" font-family="Inter, DejaVu Sans, sans-serif" font-size="14" font-weight="800" fill="{NAVY}">{n}</text>'
lab = lambda x, y, t: f'<text x="{x}" y="{y}" font-family="Inter, DejaVu Sans, sans-serif" font-size="11" font-weight="700" fill="#4A5070">{t}</text>'
d = f'''<svg viewBox="0 0 400 330" width="100%" xmlns="http://www.w3.org/2000/svg">
<rect x="0" y="0" width="400" height="330" fill="#FFFDF8"/>
{lab(14, 22, "INSIDE")}
{lab(300, 22, "OUTSIDE")}
<rect x="262" y="0" width="22" height="330" fill="{LGREY}" stroke="{NAVY}" stroke-width="3"/>
<rect x="24" y="52" width="200" height="66" rx="16" fill="#FFFFFF" stroke="{NAVY}" stroke-width="4"/>
<rect x="44" y="64" width="110" height="12" rx="6" fill="{MINT}" stroke="{NAVY}" stroke-width="3"/>
<path d="M40 104 L208 104" stroke="{NAVY}" stroke-width="4" stroke-linecap="round"/>
<rect x="60" y="180" width="34" height="62" rx="8" fill="#FFFFFF" stroke="{NAVY}" stroke-width="4"/>
<rect x="68" y="190" width="18" height="12" rx="2" fill="{MINT}" stroke="{NAVY}" stroke-width="2"/>
<path d="M224 80 L246 80 L246 236 L300 236" fill="none" stroke="{NAVY}" stroke-width="5" stroke-linejoin="round"/>
<path d="M224 92 L236 92 L236 246 L300 246" fill="none" stroke="{NAVY}" stroke-width="5" stroke-linejoin="round"/>
<rect x="300" y="200" width="88" height="80" rx="8" fill="#FFFFFF" stroke="{NAVY}" stroke-width="4"/>
<circle cx="336" cy="240" r="24" fill="{MINT}" stroke="{NAVY}" stroke-width="3"/>
<line x1="318" y1="230" x2="354" y2="230" stroke="{NAVY}" stroke-width="3" stroke-linecap="round"/>
<line x1="314" y1="240" x2="358" y2="240" stroke="{NAVY}" stroke-width="3" stroke-linecap="round"/>
<line x1="318" y1="250" x2="354" y2="250" stroke="{NAVY}" stroke-width="3" stroke-linecap="round"/>
<line x1="290" y1="292" x2="396" y2="292" stroke="{NAVY}" stroke-width="4" stroke-linecap="round"/>
{mk(118, 222, 1)}
{mk(100, 40, 2)}
{mk(190, 148, 3)}
{mk(212, 236, 4)}
{mk(372, 184, 5)}
<line x1="104" y1="222" x2="96" y2="214" stroke="{NAVY}" stroke-width="3"/>
<line x1="100" y1="54" x2="100" y2="62" stroke="{NAVY}" stroke-width="3"/>
<line x1="190" y1="134" x2="190" y2="120" stroke="{NAVY}" stroke-width="3"/>
<line x1="226" y1="236" x2="234" y2="236" stroke="{NAVY}" stroke-width="3"/>
<line x1="372" y1="198" x2="372" y2="202" stroke="{NAVY}" stroke-width="3"/>
</svg>'''
items = [
    ("Remote", "Cool mode, and a set temperature below the room's. Samsung."),
    ("Air filter", "A dusty filter affects cooling. Clean it every two weeks. Panasonic."),
    ("Indoor coil", "Ice here can be a sign of low refrigerant, or of blocked airflow. Carrier."),
    ("Refrigerant pipes", "A leak lets gas escape. A pipe longer than allowed cuts cooling. Carrier, Samsung."),
    ("Outdoor unit", "Keep it uncovered and clear of obstacles. Samsung."),
]
nl = "<ol class='nl'>" + "".join(f"<li><div class='num'>{i+1}</div><div><b>{a}</b><span>{b}</span></div></li>" for i, (a, b) in enumerate(items)) + "</ol>"
i2 = card("Before a gas top-up", "Where a split aircon stops cooling",
          "Check points 1, 2 and 5 yourself. Points 3 and 4 are for a technician.",
          f"<div class='split'><div class='fig'>{d}</div>{nl}</div>",
          callout="Carrier says refrigerant should not be added just because cooling has dropped. Ask for a leak check before anyone tops up the gas.",
          src="Sources: Samsung Singapore support; Panasonic Singapore; Carrier. Simplified diagram, not to scale.")

save_and_render({
    "cover-aircon-not-cold": cover(c),
    "aircon-not-cold-9-causes-checklist": i1,
    "aircon-gas-top-up-where-cooling-fails-diagram": i2,
}, OUT)
