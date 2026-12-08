#!/usr/bin/env python3
"""
USAIPOLITICS.COM - Brand asset generator (stdlib only).

Generates: favicon.svg, favicon.ico (16+32 px), apple-touch-icon.png (180),
icon-192.png, icon-512.png, og-image.png (1200x630).
Design: simplified US-flag tile (5 stripes + blue canton + white star).

Run:  python make_brand_assets.py
"""

import math
import os
import struct
import zlib

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

NAVY_DEEP = (5, 8, 17)       # 050811
NAVY = (10, 15, 29)          # 0a0f1d
RED = (220, 38, 38)          # dc2626
WHITE = (248, 250, 252)      # f8fafc
BLUE = (37, 99, 235)         # 2563eb
MUTED = (148, 163, 184)      # 94a3b8
TRANSPARENT = (0, 0, 0, 0)


# ---------- PNG / ICO writers ----------

def png_bytes(canvas):
    height = len(canvas)
    width = len(canvas[0])
    raw = bytearray()
    for row in canvas:
        raw.append(0)  # filter: none
        for (r, g, b, a) in row:
            raw += bytes((r, g, b, a))

    def chunk(tag, data):
        out = struct.pack(">I", len(data)) + tag + data
        return out + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    ihdr = struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0)  # 8-bit RGBA
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(bytes(raw), 9)) + chunk(b"IEND", b""))


def write_png(path, canvas):
    data = png_bytes(canvas)
    with open(path, "wb") as f:
        f.write(data)
    return len(data)


def write_ico(path, entries):
    """entries: list of (png_bytes, size)"""
    header = struct.pack("<HHH", 0, 1, len(entries))
    offset = 6 + 16 * len(entries)
    dir_entries = b""
    blob = b""
    for png, size in entries:
        dir_entries += struct.pack("<BBBBHHII", size % 256, size % 256, 0, 0, 1, 32, len(png), offset)
        blob += png
        offset += len(png)
    with open(path, "wb") as f:
        f.write(header + dir_entries + blob)
    return offset


# ---------- drawing primitives ----------

def make_canvas(width, height, fill=TRANSPARENT):
    return [[fill for _ in range(width)] for _ in range(height)]


def put(canvas, x, y, color):
    if 0 <= y < len(canvas) and 0 <= x < len(canvas[0]):
        canvas[y][x] = color


def fill_rect(canvas, x, y, w, h, color):
    for yy in range(max(0, y), min(len(canvas), y + h)):
        for xx in range(max(0, x), min(len(canvas[0]), x + w)):
            canvas[yy][xx] = color


def star_points(cx, cy, r_out, r_in, points=5):
    pts = []
    for i in range(points * 2):
        ang = math.radians(-90 + i * 180.0 / points)
        r = r_out if i % 2 == 0 else r_in
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    return pts


def point_in_poly(x, y, pts):
    inside = False
    j = len(pts) - 1
    for i in range(len(pts)):
        xi, yi = pts[i]
        xj, yj = pts[j]
        if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi) + xi:
            inside = not inside
        j = i
    return inside


def draw_star(canvas, cx, cy, r_out, r_in, color):
    pts = star_points(cx, cy, r_out, r_in)
    reach = int(r_out) + 2
    for y in range(max(0, int(cy - reach)), min(len(canvas), int(cy + reach) + 1)):
        for x in range(max(0, int(cx - reach)), min(len(canvas[0]), int(cx + reach) + 1)):
            if point_in_poly(x + 0.5, y + 0.5, pts):
                canvas[y][x] = color


def rounded_inside(x, y, size, radius):
    px_, py_ = x + 0.5, y + 0.5
    if radius <= 0:
        return True
    cx = min(max(px_, radius), size - radius)
    cy = min(max(py_, radius), size - radius)
    dx = px_ - cx
    dy = py_ - cy
    return dx * dx + dy * dy <= radius * radius


# ---------- flag tile ----------

def draw_flag_tile(canvas, size, rounded=True, radius_frac=0.16):
    """US-flag-inspired tile: 5 stripes, blue canton, white star."""
    stripes = [RED, WHITE, RED, WHITE, RED]
    stripe_h = size / 5.0
    radius = size * radius_frac if rounded else 0.0
    canton_w = size * 0.44
    canton_h = stripe_h * 3
    star_cx = canton_w / 2.0
    star_cy = canton_h / 2.0
    star_r = min(canton_w, canton_h) * 0.38

    for y in range(size):
        for x in range(size):
            if rounded and not rounded_inside(x, y, size, radius):
                continue  # transparent corners
            stripe_idx = min(int(y / stripe_h), 4)
            canvas[y][x] = stripes[stripe_idx] + (255,)
    for y in range(int(canton_h)):
        for x in range(int(canton_w)):
            canvas[y][x] = BLUE + (255,)
    draw_star(canvas, star_cx, star_cy, star_r, star_r * 0.42, WHITE + (255,))


def build_icon(size, rounded=True):
    canvas = make_canvas(size, size)
    draw_flag_tile(canvas, size, rounded=rounded)
    return canvas


# ---------- pixel font (5x7) ----------

FONT = {
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "C": ["01110", "10001", "10000", "10000", "10000", "10001", "01110"],
    "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    "F": ["11111", "10000", "10000", "11110", "10000", "10000", "10000"],
    "H": ["10001", "10001", "10001", "11111", "10001", "10001", "10001"],
    "I": ["11111", "00100", "00100", "00100", "00100", "00100", "11111"],
    "L": ["10000", "10000", "10000", "10000", "10000", "10000", "11111"],
    "M": ["10001", "11011", "10101", "10101", "10001", "10001", "10001"],
    "O": ["01110", "10001", "10001", "10001", "10001", "10001", "01110"],
    "P": ["11110", "10001", "10001", "11110", "10000", "10000", "10000"],
    "R": ["11110", "10001", "10001", "11110", "10100", "10010", "10001"],
    "S": ["01111", "10000", "10000", "01110", "00001", "00001", "11110"],
    "T": ["11111", "00100", "00100", "00100", "00100", "00100", "00100"],
    "U": ["10001", "10001", "10001", "10001", "10001", "10001", "01110"],
    "W": ["10001", "10001", "10001", "10101", "10101", "11011", "10001"],
    ".": ["00000", "00000", "00000", "00000", "00000", "01100", "01100"],
    " ": ["00000", "00000", "00000", "00000", "00000", "00000", "00000"],
}


def draw_text(canvas, text, x0, y0, scale, color, spacing=1):
    x = x0
    for ch in text.upper():
        glyph = FONT.get(ch, FONT[" "])
        for gy, row in enumerate(glyph):
            for gx, on in enumerate(row):
                if on == "1":
                    for sy in range(scale):
                        for sx in range(scale):
                            put(canvas, x + gx * scale + sx, y0 + gy * scale + sy, color)
        x += (5 + spacing) * scale
    return x - spacing * scale


# ---------- og image ----------

def build_og_image():
    W, H = 1200, 630
    canvas = make_canvas(W, H)
    top, bottom = NAVY_DEEP, (13, 21, 38)
    for y in range(H):
        t = y / (H - 1)
        color = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3)) + (255,)
        for x in range(W):
            canvas[y][x] = color
    # flag tile on the left
    tile = 150
    tx, ty = 92, 240
    flag = build_icon(tile, rounded=True)
    for y in range(tile):
        for x in range(tile):
            r, g, b, a = flag[y][x]
            if a:
                canvas[ty + y][tx + x] = (r, g, b, 255)
    # brand title (pixel font, white)
    title_width = draw_text(canvas, "USAIPOLITICS.COM", 290, 248, 7, WHITE + (255,), spacing=2)
    # red underline matching ink width
    fill_rect(canvas, 290, 316, title_width - 290, 6, RED + (255,))
    # tagline
    draw_text(canvas, "THE PREMIERE PLACE TO FOLLOW AI POLITICS", 292, 340, 3, MUTED + (255,), spacing=1)
    return canvas


# ---------- favicon.svg ----------

def build_svg():
    S = 64.0
    stripe_h = S / 5
    cols = ["#dc2626", "#f8fafc", "#dc2626", "#f8fafc", "#dc2626"]
    stripes = "".join(
        f'<rect x="0" y="{i * stripe_h:.2f}" width="{S:.0f}" height="{stripe_h + 0.6:.2f}" fill="{c}"/>'
        for i, c in enumerate(cols)
    )
    canton_w, canton_h = S * 0.44, stripe_h * 3
    canton = f'<rect x="0" y="0" width="{canton_w:.2f}" height="{canton_h:.2f}" fill="#2563eb"/>'
    star_r = min(canton_w, canton_h) * 0.38
    pts = star_points(canton_w / 2, canton_h / 2, star_r, star_r * 0.42)
    d = "M " + " L ".join(f"{x:.2f} {y:.2f}" for x, y in pts) + " Z"
    star = f'<path d="{d}" fill="#f8fafc"/>'
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">\n'
        '<defs><clipPath id="rr"><rect width="64" height="64" rx="10"/></clipPath></defs>\n'
        f'<g clip-path="url(#rr)">\n{stripes}\n{canton}\n{star}\n</g>\n</svg>\n'
    )


def main():
    outputs = {}

    svg_path = os.path.join(BASE_DIR, "favicon.svg")
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(build_svg())
    outputs["favicon.svg"] = os.path.getsize(svg_path)

    ico16 = png_bytes(build_icon(16, rounded=True))
    ico32 = png_bytes(build_icon(32, rounded=True))
    ico_path = os.path.join(BASE_DIR, "favicon.ico")
    write_ico(ico_path, [(ico16, 16), (ico32, 32)])
    outputs["favicon.ico"] = os.path.getsize(ico_path)

    outputs["apple-touch-icon.png"] = write_png(
        os.path.join(BASE_DIR, "apple-touch-icon.png"), build_icon(180, rounded=False))
    outputs["icon-192.png"] = write_png(
        os.path.join(BASE_DIR, "icon-192.png"), build_icon(192, rounded=False))
    outputs["icon-512.png"] = write_png(
        os.path.join(BASE_DIR, "icon-512.png"), build_icon(512, rounded=False))
    outputs["og-image.png"] = write_png(
        os.path.join(BASE_DIR, "og-image.png"), build_og_image())

    print("Generated brand assets:")
    for name, size in outputs.items():
        print(f"  {name:24s} {size / 1024:8.1f} KB")


if __name__ == "__main__":
    main()
