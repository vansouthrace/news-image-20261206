#!/usr/bin/env python3
"""Render the world-news poster for Sunday, 6 December 2026.

Draws a clean newspaper-style poster with PIL only: a big date header and
one panel per story, each with a simple drawn illustration (shapes, no
borrowed photos), a short headline and a factual sublabel. Run it, then
look at the PNG and fix any legibility problem before shipping it.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
HERE = os.path.dirname(os.path.abspath(__file__))
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

NAVY = (16, 31, 60)
GOLD = (201, 162, 39)
PAPER = (247, 243, 234)
INK = (24, 24, 24)
GREY = (90, 90, 90)
RED = (185, 28, 28)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def wrap(text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def center_text(y, text, fnt, fill, cx=W // 2):
    d.text((cx - d.textlength(text, font=fnt) / 2, y), text, font=fnt, fill=fill)


# ---------------------------------------------------------------- header
d.rectangle([0, 0, W, 140], fill=NAVY)
d.rectangle([0, 140, W, 146], fill=GOLD)
center_text(14, "WORLD NEWS", ImageFont.truetype(BOLD, 24), GOLD)
center_text(46, "SUNDAY, 6 DECEMBER 2026", ImageFont.truetype(BOLD, 58), (255, 255, 255))
center_text(112, "Six stories that defined the day", ImageFont.truetype(REG, 21), (190, 200, 220))

# ---------------------------------------------------------------- art
def art_flag_us(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(219, 231, 243))
    # US flag, left half
    fx, fy, fw, fh = x + 14, y + 10, 210, 80
    for i in range(13):
        col = RED if i % 2 == 0 else (255, 255, 255)
        d.rectangle([fx, fy + i * fh // 13, fx + fw, fy + (i + 1) * fh // 13], fill=col)
    d.rectangle([fx, fy, fx + fw * 2 // 5, fy + fh * 7 // 13], fill=(30, 58, 120))
    for r in range(4):
        for c in range(5):
            d.ellipse([fx + 8 + c * 15, fy + 6 + r * 9, fx + 13 + c * 15, fy + 10 + r * 9], fill=(255, 255, 255))
    # courthouse, right half
    bx, by = x + 250, y + 24
    d.polygon([(bx, by), (bx + 190, by), (bx + 95, by - 14)], fill=(70, 70, 70))
    d.rectangle([bx, by, bx + 190, by + 70], fill=(120, 120, 120))
    for i in range(4):
        cx = bx + 18 + i * 46
        d.rectangle([cx, by + 10, cx + 14, by + 70], fill=(230, 230, 230))
    d.rectangle([bx - 6, by + 70, bx + 196, by + 76], fill=(70, 70, 70))


def art_tunnel_fire(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(40, 40, 40))
    # tunnel mouth, contained in the art area
    d.ellipse([x + 70, y + 6, x + w - 70, y + h - 6], fill=(12, 12, 12))
    d.ellipse([x + 70, y + 6, x + w - 70, y + h - 6], outline=(140, 140, 140), width=5)
    # flames inside the mouth
    cx = x + w // 2
    for (col, s) in [((220, 60, 20), 66), ((245, 130, 20), 48), ((250, 200, 60), 30)]:
        d.polygon([(cx - s, y + h - 8), (cx - s // 3, y + 30), (cx, y + 12), (cx + s // 3, y + 30), (cx + s, y + h - 8)], fill=col)
    # truck silhouette, light grey so it reads against the dark mouth
    tx, ty = x + 140, y + h - 40
    d.rectangle([tx, ty, tx + 150, ty + 26], fill=(170, 170, 170))
    d.rectangle([tx + 150, ty + 8, tx + 184, ty + 26], fill=(170, 170, 170))
    d.rectangle([tx + 154, ty + 12, tx + 180, ty + 22], fill=(220, 230, 240))
    for wx in (tx + 26, tx + 118, tx + 166):
        d.ellipse([wx, ty + 20, wx + 18, ty + 38], fill=(20, 20, 20), outline=(200, 200, 200), width=2)


def art_jet_strike(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(186, 214, 235))
    d.rectangle([x, y + 96, x + w, y + h], fill=(214, 190, 150))
    # ground buildings
    for (bx, bw, bh) in [(20, 60, 26), (110, 44, 34), (360, 70, 24), (430, 40, 30)]:
        d.rectangle([x + bx, y + 96 - bh, x + bx + bw, y + 96], fill=(120, 100, 80))
    # explosion burst
    ex, ey = x + w - 110, y + 52
    pts = []
    import math
    for i in range(16):
        ang = i * math.pi / 8
        r = 46 if i % 2 == 0 else 20
        pts.append((ex + r * math.cos(ang), ey + r * math.sin(ang)))
    d.polygon(pts, fill=(245, 130, 20))
    d.ellipse([ex - 18, ey - 18, ex + 18, ey + 18], fill=(250, 200, 60))
    # jet, side profile: pointed nose, swept wing, tail fin
    jx, jy = x + 80, y + 40
    d.polygon([(jx, jy + 8), (jx + 110, jy + 8), (jx + 128, jy + 13), (jx + 110, jy + 18), (jx, jy + 18)], fill=(40, 40, 40))
    d.polygon([(jx + 48, jy + 16), (jx + 74, jy + 38), (jx + 92, jy + 16)], fill=(40, 40, 40))
    d.polygon([(jx + 6, jy + 8), (jx + 18, jy - 10), (jx + 30, jy + 8)], fill=(40, 40, 40))
    d.ellipse([jx + 96, jy + 10, jx + 104, jy + 16], fill=(120, 120, 120))


def art_mine(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 220, 200))
    # mountains
    d.polygon([(x, y + h), (x + 130, y + 18), (x + 260, y + h)], fill=(140, 110, 80))
    d.polygon([(x + 180, y + h), (x + 330, y + 30), (x + 480, y + h)], fill=(110, 85, 60))
    # mine headframe
    hx = x + 300
    d.line([(hx, y + 20), (hx - 26, y + h - 8)], fill=(50, 50, 50), width=7)
    d.line([(hx, y + 20), (hx + 26, y + h - 8)], fill=(50, 50, 50), width=7)
    d.line([(hx - 16, y + 60), (hx + 16, y + 60)], fill=(50, 50, 50), width=5)
    d.line([(hx - 22, y + 92), (hx + 22, y + 92)], fill=(50, 50, 50), width=5)
    d.ellipse([hx - 13, y + 8, hx + 13, y + 34], outline=(50, 50, 50), width=5)
    # warning triangle
    wx, wy = x + 36, y + 48
    d.polygon([(wx, wy), (wx + 56, wy), (wx + 28, wy + 48)], fill=(250, 200, 0), outline=(0, 0, 0))
    d.text((wx + 24, wy + 12), "!", font=ImageFont.truetype(BOLD, 28), fill=(0, 0, 0))


def art_memorial(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(233, 236, 228))
    # Ukrainian flag band, thinner so the crosses fit below it
    d.rectangle([x, y, x + w, y + 26], fill=(0, 91, 187))
    d.rectangle([x, y + 26, x + w, y + 52], fill=(255, 213, 0))
    # one row of memorial crosses on the green field
    for c in range(7):
        cx = x + 42 + c * 62
        cy = y + 64
        d.rectangle([cx - 3, cy, cx + 3, cy + 26], fill=(110, 110, 110))
        d.rectangle([cx - 11, cy + 6, cx + 11, cy + 12], fill=(110, 110, 110))


def art_visit(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 232, 220))
    # Great Hall silhouette
    d.rectangle([x + 150, y + 78, x + w - 150, y + h], fill=(150, 130, 110))
    d.polygon([(x + 130, y + 78), (x + w - 130, y + 78), (x + w // 2, y + 52)], fill=(120, 100, 85))
    for i in range(5):
        cx = x + 172 + i * 34
        d.rectangle([cx, y + 88, cx + 10, y + h], fill=(238, 232, 220))
    # China flag, left pole
    px = x + 60
    d.line([(px, y + 12), (px, y + h - 6)], fill=(60, 60, 60), width=5)
    d.rectangle([px + 4, y + 12, px + 104, y + 62], fill=(222, 41, 16))
    d.ellipse([px + 14, y + 20, px + 30, y + 36], fill=(255, 222, 0))
    # North Korea flag, right pole
    qx = x + w - 60
    d.line([(qx, y + 12), (qx, y + h - 6)], fill=(60, 60, 60), width=5)
    d.rectangle([qx - 104, y + 12, qx - 4, y + 62], fill=(0, 82, 180))
    d.rectangle([qx - 104, y + 26, qx - 4, y + 48], fill=(255, 255, 255))
    d.rectangle([qx - 104, y + 30, qx - 4, y + 44], fill=(222, 41, 16))
    d.ellipse([qx - 62, y + 22, qx - 42, y + 42], fill=(255, 255, 255))
    # red carpet
    d.rectangle([x, y + h - 12, x + w, y + h], fill=(185, 28, 28))


# ---------------------------------------------------------------- panels
STORIES = [
    ("UNITED STATES", "FORT HOOD SHOOTER EXECUTED",
     "Nidal Hasan put to death by firing squad in Texas, 17 years after killing 13.",
     RED, art_flag_us),
    ("CHINA", "TUNNEL FIRE KILLS 26 IN CHINA",
     "Truck blaze in a Fujian expressway tunnel.",
     (200, 90, 20), art_tunnel_fire),
    ("YEMEN", "SAUDI STRIKES HIT HOUTHIS",
     "Coalition bombs Yemen targets after threats to Riyadh and Jeddah.",
     (90, 90, 160), art_jet_strike),
    ("PAKISTAN", "MINE CAMP ATTACK IN PAKISTAN",
     "8 killed in Balochistan, incl. Australian and South African nationals; hostages seized.",
     (120, 80, 40), art_mine),
    ("UKRAINE", "600,000 RUSSIAN TROOPS KILLED",
     "UK spy chief gives the Ukraine war toll.",
     (0, 91, 187), art_memorial),
    ("CHINA", "KIM JONG UN VISITS CHINA",
     "State visit to Beijing; talks with Xi Jinping.",
     (185, 28, 28), art_visit),
]

MARGIN, GUTTER = 24, 16
PW = (W - 2 * MARGIN - GUTTER) // 2          # 480
PH = 258
TOP = 156
ART_H = 104

for idx, (kicker, head, sub, accent, art) in enumerate(STORIES):
    col, row = idx % 2, idx // 2
    px = MARGIN + col * (PW + GUTTER)
    py = TOP + row * (PH + GUTTER)
    d.rectangle([px, py, px + PW, py + PH], fill=(255, 255, 255), outline=(216, 210, 196), width=2)
    art(px + 2, py + 2, PW - 4, ART_H)
    d.rectangle([px, py + 2 + ART_H, px + PW, py + 2 + ART_H + 5], fill=accent)
    tx = px + 16
    tw = PW - 32
    ky = py + ART_H + 16
    d.text((tx, ky), kicker, font=ImageFont.truetype(BOLD, 16), fill=accent)
    hy = ky + 22
    hl = wrap(head, ImageFont.truetype(BOLD, 28), tw)
    for ln in hl[:2]:
        d.text((tx, hy), ln, font=ImageFont.truetype(BOLD, 28), fill=INK)
        hy += 33
    sy = hy + 2
    for ln in wrap(sub, ImageFont.truetype(REG, 18), tw)[:2]:
        d.text((tx, sy), ln, font=ImageFont.truetype(REG, 18), fill=GREY)
        sy += 23

# ---------------------------------------------------------------- footer
center_text(972, "Fort Hood  •  Fujian  •  Yemen  •  Balochistan  •  Ukraine  •  Beijing",
            ImageFont.truetype(REG, 19), GREY)

img.save(os.path.join(HERE, "entry.png"), optimize=True)
print("saved", os.path.join(HERE, "entry.png"), img.size)
