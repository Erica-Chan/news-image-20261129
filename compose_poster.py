#!/usr/bin/env python3
"""Draw the news-image-20261129 broadsheet: one page, 39 stories, 29 Nov 2026.

Reads stories.json beside this file and writes entry.png (1024x1024).
Every picture is coded geometry (PIL) -- no photographs, no copied art.
Deterministic: fixed data, fixed fonts, fixed draw order, no timestamps.
"""
import json, math, os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (24, 22, 20)
RED = (176, 30, 36)
BLUE = (28, 68, 128)
GOLD = (184, 134, 11)
TEAL = (14, 110, 110)
GREY = (105, 100, 92)
LIGHT = (232, 226, 214)
DARKBLUE = (32, 48, 84)

FD = "/usr/share/fonts/truetype"


def font(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)


SERIF = "liberation/LiberationSerif-Regular.ttf"
SERIF_B = "liberation/LiberationSerif-Bold.ttf"
SERIF_I = "liberation/LiberationSerif-Italic.ttf"
SERIF_BI = "liberation/LiberationSerif-BoldItalic.ttf"
SANS = "liberation/LiberationSans-Regular.ttf"
SANS_B = "liberation/LiberationSans-Bold.ttf"
SYM = "dejavu/DejaVuSans-Bold.ttf"


def wrap(draw, text, fnt, width):
    """Greedy word wrap to pixel width; returns list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, lines, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x0, x1, y, fill=INK, width=2):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


# ---------------------------------------------------------------- scenes
def scene(draw, kind, x, y, w, h):
    """One small coded illustration per story kind, inside box (x,y,w,h)."""
    cx, cy = x + w // 2, y + h // 2
    if kind == "ballot":  # Spain: ballot box + seat bars
        draw.rectangle([x, y, x + w, y + h], fill=(233, 226, 208))
        draw.rectangle([x + 14, cy - 6, x + w - 14, y + h - 12], fill=BLUE)
        draw.rectangle([x + 14, cy - 6, x + w - 14, cy + 2], fill=(20, 52, 100))
        draw.rectangle([cx - 34, cy - 26, cx + 34, cy - 6], fill=(255, 255, 255),
                       outline=INK, width=2)
        draw.line([(cx - 20, cy - 16), (cx - 6, cy - 8), (cx + 22, cy - 24)],
                  fill=RED, width=3)
        bars = [("PP", 133, RED), ("PSOE", 115, BLUE), ("VOX", 52, GOLD)]
        bx = x + 14
        for name, seats, col in bars:
            bw = int((w - 28) * seats / 133)
            draw.rectangle([bx, y + h - 10, bx + bw, y + h - 4], fill=col)
            bx += bw + 2
    elif kind == "tanker":  # Hormuz: burning tanker on a dark sea
        draw.rectangle([x, y, x + w, y + h], fill=(52, 58, 74))
        for i in range(5):
            yy = y + h - 14 - i * 3
            draw.arc([x - 20 + i * 8, yy, x + w + 20, yy + 10], 200, 340,
                     fill=(120, 130, 150), width=2)
        hull_y = y + int(h * 0.62)
        draw.rectangle([x + 18, hull_y, x + w - 18, hull_y + 16],
                       fill=(40, 36, 34))
        draw.rectangle([x + 18, hull_y, x + w - 18, hull_y + 6],
                       fill=(176, 30, 36))
        draw.rectangle([x + w // 2 - 6, hull_y - 18, x + w // 2 + 6, hull_y],
                       fill=(60, 56, 52))
        fy = y + int(h * 0.30)
        for dx, dy, r, col in [(-26, 0, 11, (240, 120, 20)),
                               (-8, -8, 13, (250, 180, 40)),
                               (12, 0, 9, (240, 120, 20)),
                               (28, -6, 7, (250, 180, 40))]:
            draw.ellipse([cx + dx - r, fy + dy - r, cx + dx + r, fy + dy + r],
                         fill=col)
        for dx, dy in [(-34, -14), (34, -18)]:
            draw.ellipse([cx + dx - 7, fy + dy - 6, cx + dx + 7, fy + dy + 6],
                         fill=(90, 88, 84))
    elif kind == "count":  # Taiwan: counted ballots + tally
        draw.rectangle([x, y, x + w, y + h], fill=(226, 232, 226))
        for i, col in enumerate([(255, 255, 255), (255, 255, 255),
                                 (255, 255, 255)]):
            px = x + 16 + i * 34
            draw.rectangle([px, y + 16, px + 30, y + h - 16], fill=col,
                           outline=INK, width=1)
            draw.line([(px + 6, y + 26), (px + 12, y + 32), (px + 24, y + 20)],
                      fill=RED, width=2)
        draw.text((x + w - 62, y + 8), "62%", font=font(SERIF_B, 26), fill=RED)
        draw.text((x + w - 62, y + 36), "YES", font=font(SANS_B, 11), fill=INK)
        for i in range(4):
            xx = x + 16 + i * 7
            draw.line([(xx, y + h - 12), (xx, y + h - 26)], fill=INK, width=2)
        draw.line([(x + 14, y + h - 19), (x + 44, y + h - 19)], fill=INK, width=2)
    elif kind == "drones":  # Ukraine: night sky, drone dots, burst
        draw.rectangle([x, y, x + w, y + h], fill=(18, 24, 48))
        for dx, dy in [(-60, -14), (-30, 8), (0, -20), (30, 4), (58, -10),
                       (-45, 18), (45, 16)]:
            draw.ellipse([cx + dx - 2, cy + dy - 2, cx + dx + 2, cy + dy + 2],
                         fill=(250, 200, 80))
            draw.line([(cx + dx - 12, cy + dy + 4), (cx + dx, cy + dy)],
                      fill=(250, 200, 80), width=1)
        for ang in range(0, 360, 45):
            a = math.radians(ang)
            draw.line([(cx, cy), (cx + int(22 * math.cos(a)),
                                  cy + int(22 * math.sin(a)))],
                      fill=(255, 120, 40), width=2)
        draw.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=(255, 200, 60))
    elif kind == "wedding":  # Myanmar: broken hall arch, blast
        draw.rectangle([x, y, x + w, y + h], fill=(238, 226, 214))
        draw.arc([x + 20, y + 6, x + w - 20, y + h - 6], 180, 360,
                 fill=GOLD, width=4)
        draw.line([(x + 20, cy + 6), (x + 20, y + h - 6)], fill=GOLD, width=3)
        draw.line([(x + w - 20, cy + 6), (x + w - 20, y + h - 6)], fill=GOLD,
                  width=3)
        for ang in range(0, 360, 30):
            a = math.radians(ang)
            r1, r2 = 6, 20
            draw.line([(cx + int(r1 * math.cos(a)), cy + int(r1 * math.sin(a))),
                       (cx + int(r2 * math.cos(a)), cy + int(r2 * math.sin(a)))],
                      fill=RED, width=3)
        draw.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=(255, 180, 40))
    elif kind == "school":  # Kunar: schoolhouse + blast cloud
        draw.rectangle([x, y, x + w, y + h], fill=(226, 232, 238))
        draw.rectangle([x + 22, cy - 6, x + w - 22, y + h - 10], fill=(240, 230, 200),
                       outline=INK, width=2)
        draw.polygon([(x + 16, cy - 6), (cx, cy - 26), (x + w - 16, cy - 6)],
                     fill=RED)
        for wx in (x + 34, cx - 8, x + w - 46):
            draw.rectangle([wx, cy + 4, wx + 12, cy + 16], fill=BLUE)
        for dx, dy, r in [(-24, -18, 9), (0, -26, 12), (24, -16, 9)]:
            draw.ellipse([cx + dx - r, cy + dy - r, cx + dx + r, cy + dy + r],
                         fill=(120, 118, 112))
    elif kind == "troops":  # Pakistan-Saudi: convoy + flags
        draw.rectangle([x, y, x + w, y + h], fill=(232, 228, 210))
        draw.line([(x + 8, y + h - 12), (x + w - 8, y + h - 12)], fill=INK, width=2)
        for i in range(2):
            tx = x + 22 + i * 62
            draw.rectangle([tx, cy - 8, tx + 52, cy + 12], fill=(60, 90, 60))
            draw.rectangle([tx + 34, cy - 20, tx + 52, cy - 8], fill=(60, 90, 60))
            draw.ellipse([tx + 8, cy + 10, tx + 18, cy + 20], fill=INK)
            draw.ellipse([tx + 34, cy + 10, tx + 44, cy + 20], fill=INK)
        draw.line([(x + w - 34, y + 8), (x + w - 34, y + 30)], fill=INK, width=2)
        draw.polygon([(x + w - 34, y + 8), (x + w - 14, y + 14),
                      (x + w - 34, y + 20)], fill=(20, 120, 60))
    elif kind == "parliament":  # Israel: hemicycle of seats
        draw.rectangle([x, y, x + w, y + h], fill=(238, 232, 220))
        for r, n in [(52, 9), (38, 7), (24, 5)]:
            for i in range(n):
                a = math.pi * (0.15 + 0.7 * i / max(n - 1, 1))
                px = cx + int(r * math.cos(a))
                py = cy + 18 - int(r * math.sin(a) * 0.7)
                col = RED if i % 3 == 0 else (BLUE if i % 3 == 1 else GOLD)
                draw.ellipse([px - 4, py - 4, px + 4, py + 4], fill=col)
        draw.rectangle([cx - 26, cy + 12, cx + 26, cy + 22], fill=(120, 90, 40))
    elif kind == "clinic":  # Gaza: clinic with cross
        draw.rectangle([x, y, x + w, y + h], fill=(232, 236, 232))
        draw.rectangle([x + 26, cy - 10, x + w - 26, y + h - 10],
                       fill=(255, 255, 255), outline=INK, width=2)
        draw.rectangle([cx - 4, cy - 26, cx + 4, cy - 12], fill=RED)
        draw.rectangle([cx - 11, cy - 21, cx + 11, cy - 15], fill=RED)
        draw.rectangle([x + 34, cy + 4, x + 46, cy + 14], fill=TEAL)
        draw.rectangle([cx + 6, cy + 4, cx + 18, cy + 14], fill=TEAL)
    elif kind == "flood":  # Peru/Ecuador: house in rising water
        draw.rectangle([x, y, x + w, y + h], fill=(210, 226, 236))
        for i in range(3):
            draw.line([(x + 6, y + 5 + i * 4), (x + w - 6, y + 5 + i * 4)],
                      fill=(120, 160, 200), width=1)
        draw.rectangle([x + 30, y + h - 26, x + w - 30, y + h - 12],
                       fill=(240, 230, 200), outline=INK, width=2)
        draw.polygon([(x + 24, y + h - 26), (cx, y + h - 38),
                      (x + w - 24, y + h - 26)], fill=RED)
        for k in range(2):
            yy = y + h - 11 + k * 4
            draw.arc([x + 8, yy, x + w - 8, yy + 6], 0, 180,
                     fill=(40, 90, 140), width=2)
    elif kind == "victory":  # Australia: rostrum + confetti
        draw.rectangle([x, y, x + w, y + h], fill=(226, 232, 226))
        for i, col in enumerate([GOLD, (200, 200, 200), (180, 120, 60)]):
            px = x + 24 + i * 42
            ph = 34 - i * 8 if i else 34
            draw.rectangle([px, y + h - 12 - ph, px + 34, y + h - 12], fill=col)
        draw.text((x + 34, y + h - 44), "1", font=font(SERIF_B, 20), fill=INK)
        for dx, dy, col in [(-40, -14, RED), (-10, -18, BLUE), (20, -12, GOLD),
                            (45, -18, TEAL), (0, -6, RED)]:
            draw.rectangle([cx + dx - 3, cy + dy - 2, cx + dx + 3, cy + dy + 2],
                           fill=col)
    elif kind == "court":  # Duterte: scales of justice + columns
        draw.rectangle([x, y, x + w, y + h], fill=(236, 232, 226))
        draw.line([(cx, y + 8), (cx, y + h - 14)], fill=INK, width=3)
        draw.line([(cx - 34, y + 16), (cx + 34, y + 16)], fill=INK, width=3)
        for s in (-1, 1):
            draw.line([(cx + 30 * s, y + 16), (cx + 30 * s, y + 30)],
                      fill=INK, width=2)
            draw.arc([cx + 30 * s - 12, y + 28, cx + 30 * s + 12, y + 44],
                     0, 180, fill=GOLD, width=3)
        draw.rectangle([cx - 22, y + h - 12, cx + 22, y + h - 6], fill=INK)
    elif kind == "rally":  # Georgia: crowd + banners
        draw.rectangle([x, y, x + w, y + h], fill=(232, 226, 238))
        draw.rectangle([x + 12, y + 8, x + w - 12, y + 24], fill=BLUE)
        draw.text((x + 18, y + 10), "EU", font=font(SANS_B, 11), fill=(255, 255, 255))
        for i in range(9):
            px = x + 16 + i * 16
            draw.ellipse([px, cy - 2, px + 11, cy + 9], fill=(200, 170, 140))
            draw.rectangle([px - 2, cy + 9, px + 13, y + h - 8],
                           fill=(90, 110, 160) if i % 2 else (160, 90, 90))
        draw.line([(x + w - 40, y + 26), (x + w - 40, y + 44)], fill=INK, width=2)
        draw.rectangle([x + w - 40, y + 26, x + w - 16, y + 36], fill=RED)
    else:
        draw.rectangle([x, y, x + w, y + h], fill=LIGHT)


# ---------------------------------------------------------------- map
CONTINENTS = [
    [(0.06, 0.24), (0.10, 0.18), (0.16, 0.20), (0.20, 0.28), (0.17, 0.36),
     (0.10, 0.38), (0.06, 0.32)],  # North America
    [(0.20, 0.52), (0.24, 0.48), (0.27, 0.54), (0.25, 0.64), (0.21, 0.62)],
    [(0.44, 0.16), (0.50, 0.14), (0.55, 0.20), (0.52, 0.28), (0.46, 0.26)],
    [(0.52, 0.38), (0.56, 0.34), (0.60, 0.40), (0.58, 0.52), (0.54, 0.56),
     (0.51, 0.46)],  # Africa
    [(0.58, 0.18), (0.66, 0.14), (0.74, 0.16), (0.78, 0.24), (0.72, 0.30),
     (0.64, 0.30), (0.58, 0.26)],  # Asia
    [(0.76, 0.60), (0.82, 0.58), (0.86, 0.64), (0.82, 0.70), (0.77, 0.66)],
]


def draw_map(draw, x, y, w, h, pins):
    draw.rectangle([x, y, x + w, y + h], fill=(214, 226, 232),
                   outline=INK, width=1)
    for poly in CONTINENTS:
        pts = [(x + px * w, y + py * h) for px, py in poly]
        draw.polygon(pts, fill=(196, 190, 172), outline=(120, 114, 100))
    for pin in pins:
        px, py = x + pin["x"] * w, y + pin["y"] * h
        draw.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED,
                     outline=(255, 255, 255), width=1)
        draw.text((px - 3, py - 7), str(pin["n"]), font=font(SYM, 9),
                  fill=(255, 255, 255))
    draw.text((x + 6, y + h - 16), "10 PINNED STORIES",
              font=font(SANS_B, 9), fill=INK)


# ---------------------------------------------------------------- poster
def build():
    data = json.load(open(os.path.join(HERE, "stories.json")))
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx, gx = 16, 10  # margin, gutter

    # Masthead
    d.text((W // 2, 12), data["masthead"], font=font(SERIF_B, 47),
           fill=INK, anchor="ma")
    rule(d, mx, W - mx, 66)
    d.text((W // 2, 72), data["date"].upper(), font=font(SERIF_B, 30),
           fill=RED, anchor="ma")
    sub = wrap(d, data["subhead"], font(SERIF_I, 17), W - 2 * mx - 40)
    yy = 108
    for line in sub:
        d.text((W // 2, yy), line, font=font(SERIF_I, 17), fill=RED, anchor="ma")
        yy += 20
    rule(d, mx, W - mx, yy + 2, width=3)

    # Numbers strip
    ny = yy + 8
    cell_w = (W - 2 * mx - 4 * gx) // 5
    for i, num in enumerate(data["numbers"]):
        cx0 = mx + i * (cell_w + gx)
        d.rectangle([cx0, ny, cx0 + cell_w, ny + 46], fill=(255, 255, 255),
                    outline=INK, width=1)
        d.text((cx0 + cell_w // 2, ny + 3), num["figure"],
               font=font(SERIF_B, 19), fill=RED, anchor="ma")
        lab = wrap(d, num["label"], font(SANS, 9), cell_w - 8)
        ly = ny + 26
        for line in lab[:2]:
            d.text((cx0 + cell_w // 2, ly), line, font=font(SANS, 9),
                   fill=INK, anchor="ma")
            ly += 11

    # Region chips
    ry = ny + 56
    cx0 = mx
    for region in data["regions"]:
        fnt = font(SANS_B, 9)
        tw = int(d.textlength(region, font=fnt)) + 14
        d.rounded_rectangle([cx0, ry, cx0 + tw, ry + 18], radius=9,
                            outline=INK, width=1, fill=(255, 255, 255))
        d.text((cx0 + 7, ry + 4), region, font=fnt, fill=INK)
        cx0 += tw + 6

    # Three leads
    ly = ry + 28
    lw = (W - 2 * mx - 2 * gx) // 3
    lh = 212
    for i, lead in enumerate(data["leads"]):
        x0 = mx + i * (lw + gx)
        d.rectangle([x0, ly, x0 + lw, ly + lh], fill=(255, 255, 255),
                    outline=INK, width=1)
        d.rectangle([x0, ly, x0 + lw, ly + 20], fill=RED)
        d.text((x0 + 8, ly + 4), f"{lead['n']}  {lead['kicker']}",
               font=font(SANS_B, 11), fill=(255, 255, 255))
        scene(d, lead["scene"], x0 + 1, ly + 21, lw - 2, 78)
        ty = ly + 106
        head = wrap(d, lead["headline"], font(SERIF_B, 17), lw - 16)
        ty = text_block(d, x0 + 8, ty, head[:2], font(SERIF_B, 17), INK, 20)
        body = wrap(d, lead["body"], font(SANS, 11), lw - 16)
        ty = text_block(d, x0 + 8, ty + 2, body[:3], font(SANS, 11), INK, 14)
        d.text((x0 + 8, ly + lh - 18), lead["stat"], font=font(SANS_B, 10),
               fill=RED)

    # Ten mid cards, two rows of five
    my = ly + lh + 8
    mw = (W - 2 * mx - 4 * gx) // 5
    mh = 112
    for row in range(2):
        for col in range(5):
            mid = data["mids"][row * 5 + col]
            x0 = mx + col * (mw + gx)
            y0 = my + row * (mh + 6)
            d.rectangle([x0, y0, x0 + mw, y0 + mh], fill=(255, 255, 255),
                        outline=INK, width=1)
            scene(d, mid["scene"], x0 + 1, y0 + 1, mw - 2, 44)
            d.text((x0 + 5, y0 + 48), f"{mid['n']} · {mid['kicker']}",
                   font=font(SANS_B, 8), fill=RED)
            head = wrap(d, mid["headline"], font(SERIF_B, 12), mw - 10)
            ty = text_block(d, x0 + 5, y0 + 60, head[:2], font(SERIF_B, 12),
                            INK, 14)
            body = wrap(d, mid["body"], font(SANS, 9), mw - 10)
            text_block(d, x0 + 5, ty + 1, body[:2], font(SANS, 9), INK, 11)

    # Also-on list, all 26 in two columns
    ay = my + 2 * mh + 14
    d.text((mx, ay), "ALSO ON — THE REST OF THE DAY",
           font=font(SANS_B, 11), fill=INK)
    rule(d, mx + 250, W - mx, ay + 8, fill=GREY, width=1)
    col_w = (W - 2 * mx - gx) // 2
    for i, item in enumerate(data["also"]):
        col = i // 13
        row = i % 13
        x0 = mx + col * (col_w + gx)
        y0 = ay + 18 + row * 11
        d.text((x0, y0), f"{14 + i}.", font=font(SANS_B, 9), fill=RED)
        d.text((x0 + 22, y0), item["text"], font=font(SANS, 9), fill=INK)

    # Bottom band: map, UTC timeline, date check + legend + sources
    by = ay + 18 + 13 * 11 + 10
    bw = (W - 2 * mx - 2 * gx) // 3
    bh = H - by - 12
    draw_map(d, mx, by, bw, bh, data["pins"])
    tx = mx + bw + gx
    d.rectangle([tx, by, tx + bw, by + bh], fill=(255, 255, 255),
                outline=INK, width=1)
    d.text((tx + 8, by + 6), "THE DAY IN UTC", font=font(SANS_B, 11), fill=INK)
    rule(d, tx + 8, tx + bw - 8, by + 22, fill=GREY, width=1)
    ty = by + 28
    for point in data["timeline"]:
        d.text((tx + 8, ty), point["time"], font=font(SANS_B, 10), fill=RED)
        d.text((tx + 52, ty), point["text"], font=font(SANS, 10), fill=INK)
        ty += 16
    rx = tx + bw + gx
    d.rectangle([rx, by, rx + bw, by + bh], fill=(255, 255, 255),
                outline=INK, width=1)
    dc = wrap(d, data["datecheck"], font(SERIF_B, 12), bw - 16)
    text_block(d, rx + 8, by + 6, dc, font(SERIF_B, 12), INK, 15)
    ly2 = by + 6 + len(dc) * 15 + 4
    rule(d, rx + 8, rx + bw - 8, ly2, fill=GREY, width=1)
    leg = wrap(d, data["legend"], font(SANS, 9), bw - 16)
    ly2 = text_block(d, rx + 8, ly2 + 5, leg, font(SANS, 9), GREY, 12) + 4
    src = "Sources: " + " · ".join(data["sources"]) + "."
    src_lines = wrap(d, src, font(SANS, 8), bw - 16)
    text_block(d, rx + 8, ly2, src_lines, font(SANS, 8), GREY, 11)

    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG", optimize=True)
    print(f"wrote {out} {os.path.getsize(out)} bytes")


if __name__ == "__main__":
    build()
