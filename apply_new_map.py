import re

# Read generated SVG map
with open('generated_map.html', 'r', encoding='utf-8') as f:
    new_svg = f.read().strip()

# New CSS for SVG map
new_css = '''        /* SVG USA Map Container */
        .usa-svg-container {
            width: 100%;
            height: auto;
            max-height: 480px;
            display: flex;
            justify-content: center;
            align-items: center;
            position: relative;
            user-select: none;
        }

        .usa-svg-map {
            width: 100%;
            height: 100%;
            max-height: 460px;
            overflow: visible;
        }

        /* State SVG Styling */
        .state-group {
            cursor: pointer;
        }

        .state-tile {
            fill: #111a2f;
            stroke: #2e4474;
            stroke-width: 1.35;
            stroke-linejoin: round;
            stroke-linecap: round;
            cursor: pointer;
            pointer-events: all;
            transition: fill 0.2s ease, stroke 0.2s ease, filter 0.2s ease;
        }

        .state-tile:hover {
            fill: #1e3a66;
            stroke: var(--space-cyan);
            stroke-width: 1.9;
            filter: drop-shadow(0 0 8px rgba(56, 189, 248, 0.7));
        }

        .state-tile.active-state {
            fill: #1e40af;
            stroke: var(--patriot-gold);
            stroke-width: 2.3;
            filter: drop-shadow(0 0 10px rgba(245, 158, 11, 0.85));
        }

        .state-tile.battleground {
            stroke: rgba(245, 158, 11, 0.8);
            stroke-width: 1.45;
        }

        .state-tile.battleground:hover {
            stroke: var(--space-cyan);
            stroke-width: 2.0;
        }

        .state-label-text {
            font-family: 'Chivo Mono', monospace;
            font-size: 11px;
            font-weight: 800;
            fill: #f1f5f9;
            pointer-events: none;
            text-anchor: middle;
            dominant-baseline: central;
            paint-order: stroke fill;
            stroke: #050811;
            stroke-width: 2.6px;
            stroke-linejoin: round;
            transition: fill 0.2s ease, font-weight 0.2s ease;
        }

        .state-tile.active-state + .state-label-text,
        .state-label-text.active-text,
        .state-group:hover .state-label-text {
            fill: #ffffff;
            stroke: #020617;
            font-weight: 900;
        }

        /* Small State Callout Lines & Labeled Pills */
        .map-callout-dot {
            fill: var(--space-cyan);
            stroke: #050811;
            stroke-width: 0.8;
            pointer-events: none;
            transition: fill 0.2s ease, transform 0.2s ease;
        }

        .state-group:hover .map-callout-dot,
        .state-group.active-group .map-callout-dot {
            fill: var(--patriot-gold);
            stroke: #ffffff;
        }

        .map-callout-line {
            fill: none !important;
            stroke: rgba(56, 189, 248, 0.7);
            stroke-width: 1.3;
            stroke-dasharray: 3 3;
            pointer-events: none;
            transition: stroke 0.2s ease, stroke-width 0.2s ease;
        }

        .state-group:hover .map-callout-line,
        .state-group.active-group .map-callout-line {
            stroke: var(--space-cyan);
            stroke-width: 1.8;
            stroke-dasharray: none;
        }

        .callout-pill {
            fill: #0c1424;
            stroke: #2a3c60;
            stroke-width: 1.2;
            rx: 4;
            cursor: pointer;
            transition: all 0.2s ease;
        }

        .callout-pill + .state-label-text {
            font-size: 9px;
            font-weight: 700;
            letter-spacing: 0.2px;
            fill: #e2e8f0;
            paint-order: stroke fill;
            stroke: #040814;
            stroke-width: 2px;
        }

        .state-group:hover .callout-pill {
            fill: #1e3a66;
            stroke: var(--space-cyan);
            filter: drop-shadow(0 0 8px rgba(56, 189, 248, 0.6));
        }

        .state-group.active-group .callout-pill,
        .callout-pill.active-state {
            fill: #1e40af;
            stroke: var(--patriot-gold);
            stroke-width: 1.8;
            filter: drop-shadow(0 0 10px rgba(245, 158, 11, 0.8));
        }'''

def update_file(filename):
    with open(filename, 'r', encoding='utf-8') as f:
        content = f.read()

    # Replace CSS block from '/* SVG USA Map Container */' to '/* Mobile Horizontal Quick-State Chips Carousel */'
    css_pattern = re.compile(r'/\* SVG USA Map Container \*/.*?/\* Mobile Horizontal Quick-State Chips Carousel \*/', re.DOTALL)
    if css_pattern.search(content):
        content = css_pattern.sub(new_css + '\n\n        /* Mobile Horizontal Quick-State Chips Carousel */', content)
        print(f'[{filename}] Successfully replaced CSS block')
    else:
        print(f'[{filename}] Warning: CSS block pattern not matched')

    # Replace SVG from '<svg class="usa-svg-map" ... id="usa-vector-map" ... </svg>'
    svg_pattern = re.compile(r'<svg class="usa-svg-map"[^>]*id="usa-vector-map"[^>]*>.*?</svg>', re.DOTALL)
    if svg_pattern.search(content):
        content = svg_pattern.sub(new_svg, content)
        print(f'[{filename}] Successfully replaced SVG map')
    else:
        print(f'[{filename}] Warning: SVG map pattern not matched')

    with open(filename, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f'[{filename}] Wrote updated file')

update_file('index.html')
update_file('generate_new_index.py')
