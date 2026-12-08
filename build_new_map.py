import xml.etree.ElementTree as ET
import re

# Load us.svg
tree = ET.parse('us.svg')
root = tree.getroot()

battlegrounds = {'AZ', 'GA', 'MI', 'NV', 'NC', 'PA', 'WI'}
active_state = 'CA'

# Mapping of labels for 42 states (excluding the 9 small east coast callout states which have labels in their pills)
state_label_coords = {
    'WA': (243, 68),
    'OR': (225, 136),
    'CA': (208, 275),
    'NV': (260, 258),
    'ID': (314, 130),
    'UT': (339, 254),
    'AZ': (321, 362),
    'MT': (386, 104),
    'WY': (408, 190),
    'CO': (432, 274),
    'NM': (418, 368),
    'ND': (517, 105),
    'SD': (518, 170),
    'NE': (527, 226),
    'KS': (549, 287),
    'OK': (544, 349),
    'TX': (515, 435),
    'MN': (611, 125),
    'IA': (621, 211),
    'MO': (643, 284),
    'AR': (650, 357),
    'LA': (665, 418),
    'WI': (664, 152),
    'IL': (686, 250),
    'MS': (697, 395),
    'MI': (732, 152),
    'IN': (735, 244),
    'KY': (751, 285),
    'TN': (751, 321),
    'AL': (751, 389),
    'OH': (785, 221),
    'GA': (805, 376),
    'FL': (830, 475),
    'WV': (832, 245),
    'SC': (839, 351),
    'NC': (852, 303),
    'VA': (850, 262),
    'PA': (858, 194),
    'NY': (865, 142),
    'ME': (953, 70),
    'AK': (160, 498),
    'HI': (390, 524)
}

# East coast small states with callouts
callout_states = {
    'VT': {
        'name': 'Vermont',
        'pill_text': 'VT — Vermont',
        'origin': (910, 110),
        'mid': (955, 50),
        'pill_y': 38,
        'line_y': 50
    },
    'NH': {
        'name': 'New Hampshire',
        'pill_text': 'NH — N. Hampshire',
        'origin': (932, 104),
        'mid': (965, 88),
        'pill_y': 76,
        'line_y': 88
    },
    'MA': {
        'name': 'Massachusetts',
        'pill_text': 'MA — Mass.',
        'origin': (940, 137),
        'mid': (970, 126),
        'pill_y': 114,
        'line_y': 126
    },
    'RI': {
        'name': 'Rhode Island',
        'pill_text': 'RI — Rhode Island',
        'origin': (944, 150),
        'mid': (972, 164),
        'pill_y': 152,
        'line_y': 164
    },
    'CT': {
        'name': 'Connecticut',
        'pill_text': 'CT — Connecticut',
        'origin': (927, 158),
        'mid': (965, 202),
        'pill_y': 190,
        'line_y': 202
    },
    'NJ': {
        'name': 'New Jersey',
        'pill_text': 'NJ — New Jersey',
        'origin': (908, 195),
        'mid': (955, 240),
        'pill_y': 228,
        'line_y': 240
    },
    'DE': {
        'name': 'Delaware',
        'pill_text': 'DE — Delaware',
        'origin': (903, 218),
        'mid': (950, 278),
        'pill_y': 266,
        'line_y': 278
    },
    'MD': {
        'name': 'Maryland',
        'pill_text': 'MD — Maryland',
        'origin': (880, 226),
        'mid': (945, 316),
        'pill_y': 304,
        'line_y': 316
    },
    'DC': {
        'name': 'District of Columbia',
        'pill_text': 'DC — Wash. D.C.',
        'origin': (880, 230),
        'mid': (940, 354),
        'pill_y': 342,
        'line_y': 354
    }
}

# Collect paths from us.svg
path_elements = {}
for p in root.findall('.//{http://www.w3.org/2000/svg}path'):
    s_id = p.attrib.get('id')
    name = p.attrib.get('data-name')
    d = p.attrib.get('d')
    path_elements[s_id] = (name, d)

print(f'Total paths parsed: {len(path_elements)}')

lines = []
lines.append('<svg class="usa-svg-map" viewBox="0 0 1140 590" id="usa-vector-map" xmlns="http://www.w3.org/2000/svg">')
lines.append('    <!-- Subtle cartographic grid lines -->')
lines.append('    <g opacity="0.08" stroke="#38bdf8" stroke-width="0.75">')
lines.append('        <line x1="0" y1="145" x2="1140" y2="145" stroke-dasharray="4 4"/>')
lines.append('        <line x1="0" y1="295" x2="1140" y2="295" stroke-dasharray="4 4"/>')
lines.append('        <line x1="0" y1="445" x2="1140" y2="445" stroke-dasharray="4 4"/>')
lines.append('        <line x1="285" y1="0" x2="285" y2="590" stroke-dasharray="4 4"/>')
lines.append('        <line x1="570" y1="0" x2="570" y2="590" stroke-dasharray="4 4"/>')
lines.append('        <line x1="855" y1="0" x2="855" y2="590" stroke-dasharray="4 4"/>')
lines.append('    </g>')
lines.append('')
lines.append('    <!-- 50 UNITED STATES & DC REALISTIC VECTOR PATHS (FROM us.svg) -->')

# First render regular 42 states
for code, (name, d) in path_elements.items():
    if code in callout_states:
        continue
    
    is_bg = code in battlegrounds
    is_act = code == active_state
    
    grp_classes = ['state-group']
    if is_bg:
        grp_classes.append('battleground')
    if is_act:
        grp_classes.append('active-group')
    
    tile_classes = ['state-tile']
    if is_bg:
        tile_classes.append('battleground')
    if is_act:
        tile_classes.append('active-state')
        
    lines.append(f'    <!-- {name} ({code}) -->')
    lines.append(f'    <g class="{" ".join(grp_classes)}" data-code="{code}" data-name="{name}">')
    lines.append(f'        <path class="{" ".join(tile_classes)}" d="{d}" />')
    
    if code in state_label_coords:
        lx, ly = state_label_coords[code]
        lbl_classes = ['state-label-text']
        if is_act:
            lbl_classes.append('active-text')
        lines.append(f'        <text class="{" ".join(lbl_classes)}" x="{lx}" y="{ly}">{code}</text>')
    lines.append('    </g>')
    lines.append('')

lines.append('    <!-- SMALL EAST COAST STATES WITH PRECISION CALLOUT LINES & INTERACTIVE PILLS -->')

# Callout states in ordered vertical display
callout_order = ['VT', 'NH', 'MA', 'RI', 'CT', 'NJ', 'DE', 'MD', 'DC']
for code in callout_order:
    info = callout_states[code]
    name, d = path_elements[code]
    
    is_bg = code in battlegrounds
    is_act = code == active_state
    
    grp_classes = ['state-group']
    if is_bg:
        grp_classes.append('battleground')
    if is_act:
        grp_classes.append('active-group')
        
    tile_classes = ['state-tile']
    if is_bg:
        tile_classes.append('battleground')
    if is_act:
        tile_classes.append('active-state')
        
    pill_classes = ['state-tile', 'callout-pill']
    if is_act:
        pill_classes.append('active-state')
        
    ox, oy = info['origin']
    mx, my = info['mid']
    ly = info['line_y']
    py = info['pill_y']
    pill_text = info['pill_text']
    
    lines.append(f'    <!-- {name} ({code}) -->')
    lines.append(f'    <g class="{" ".join(grp_classes)}" data-code="{code}" data-name="{name}">')
    lines.append(f'        <path class="{" ".join(tile_classes)}" d="{d}" />')
    if code == 'DC':
        lines.append(f'        <circle class="{" ".join(tile_classes)}" cx="{ox}" cy="{oy}" r="4.5" />')
    lines.append(f'        <circle class="map-callout-dot" cx="{ox}" cy="{oy}" r="2" />')
    lines.append(f'        <polyline class="map-callout-line" fill="none" points="{ox},{oy} {mx},{ly} 990,{ly}" />')
    lines.append(f'        <rect class="{" ".join(pill_classes)}" x="990" y="{py}" width="138" height="24" rx="4" />')
    lines.append(f'        <text class="state-label-text" x="1059" y="{ly}">{pill_text}</text>')
    lines.append('    </g>')
    lines.append('')

lines.append('</svg>')

svg_output = '\n'.join(lines)
with open('generated_map.html', 'w', encoding='utf-8') as f:
    f.write(svg_output)

print(f'Successfully generated map SVG! Total size: {len(svg_output)} chars')
