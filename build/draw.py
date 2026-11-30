"""Draw the Sunday 29 November 2026 news page at 1024x1024.

Renders at 2x and downscales for smooth type. All scenes are simple flat
shapes drawn in code; no photographs, no network, deterministic output.
"""
import os
import sys
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import HEROES, MIDS, BRIEFS, NUMBERS, TIMELINE, DATE_CHECK, PINS

S = 2  # supersample factor
W = 1024 * S

PAPER = (247, 241, 227)
CARD = (255, 253, 246)
NAVY = (20, 38, 63)
NAVY2 = (31, 55, 86)
RED = (179, 39, 30)
INK = (26, 26, 26)
MUTED = (107, 98, 82)
LINE = (216, 207, 184)
SKY = (196, 216, 228)
SEA = (164, 196, 214)
SAND = (233, 220, 188)
GREEN = (90, 122, 74)
OCHRE = (201, 148, 58)

FD = "/usr/share/fonts/truetype/liberation"
SERIF_B = f"{FD}/LiberationSerif-Bold.ttf"
SERIF = f"{FD}/LiberationSerif-Regular.ttf"
SERIF_I = f"{FD}/LiberationSerif-Italic.ttf"
SANS_B = f"{FD}/LiberationSans-Bold.ttf"
SANS = f"{FD}/LiberationSans-Regular.ttf"
SANS_I = f"{FD}/LiberationSans-Italic.ttf"

_cache = {}


def F(path, size):
    key = (path, size * S)
    if key not in _cache:
        _cache[key] = ImageFont.truetype(path, size * S)
    return _cache[key]


img = Image.new("RGB", (W, W), PAPER)
d = ImageDraw.Draw(img)


def xy(v):
    return v * S


def rect(x, y, w, h, fill=None, outline=None, width=1):
    d.rectangle([xy(x), xy(y), xy(x + w), xy(y + h)], fill=fill,
                outline=outline, width=max(1, int(width * S)))


def line(x1, y1, x2, y2, fill=INK, width=1):
    d.line([xy(x1), xy(y1), xy(x2), xy(y2)], fill=fill, width=max(1, int(width * S)))


def ellipse(cx, cy, rx, ry, fill=None, outline=None, width=1):
    d.ellipse([xy(cx - rx), xy(cy - ry), xy(cx + rx), xy(cy + ry)], fill=fill,
              outline=outline, width=max(1, int(width * S)))


def poly(points, fill=None, outline=None):
    d.polygon([(xy(px), xy(py)) for px, py in points], fill=fill, outline=outline)


def text(x, y, s, font, fill=INK, anchor="la"):
    d.text((xy(x), xy(y)), s, font=font, fill=fill, anchor=anchor)


def tw(s, font):
    return d.textlength(s, font=font) / S


def wrap(s, font, maxw):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if tw(t, font) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def para(x, y, s, font, maxw, lh, fill=INK, max_lines=None):
    lines = wrap(s, font, maxw)
    if max_lines and len(lines) > max_lines:
        lines = lines[:max_lines]
    for i, ln in enumerate(lines):
        text(x, y + i * lh, ln, font, fill)
    return y + len(lines) * lh


def tag_chip(x, y, label):
    """Coloured certainty tag, returns its width."""
    colours = {"CONFIRMED": (63, 122, 58), "OFFICIAL": (29, 78, 137),
               "REPORTED": (201, 120, 40), "CLAIM": (179, 39, 30),
               "TODAY": (112, 66, 150)}
    f = F(SANS_B, 8.5)
    w = tw(label, f) + 10
    rect(x, y, w, 13, fill=colours.get(label, NAVY))
    text(x + 5, y + 2.5, label, f, fill=(255, 255, 255))
    return w


def num_circle(x, y, n, r=10):
    ellipse(x, y, r, r, fill=RED)
    f = F(SANS_B, 11 if n < 10 else 9.5)
    text(x, y - 1, str(n), f, fill=(255, 255, 255), anchor="ma")


def banner(x, y, w, label, right=None, size=10.5, left_pad=8):
    """Navy banner label across the bottom of a scene."""
    rect(x, y - 17, w, 17, fill=NAVY)
    if right:
        text(x + left_pad, y - 14, label, F(SANS_B, size), fill=(255, 255, 255))
        text(x + w - 8, y - 13.5, right, F(SANS_B, 8), fill=(196, 208, 224), anchor="ra")
    else:
        text(x + w / 2, y - 14.5, label, F(SANS_B, size), fill=(255, 255, 255), anchor="ma")


def bar_graphic(x, y, w, parts):
    """Stacked horizontal poll/result bar with a legend under it."""
    cx = x
    for label, val, colour in parts:
        seg = w * val / 100.0
        hexcol = tuple(int(colour[i:i + 2], 16) for i in (1, 3, 5))
        rect(cx, y, seg, 11, fill=hexcol)
        cx += seg
    lx = x
    f = F(SANS_B, 7.5)
    for label, val, colour in parts:
        hexcol = tuple(int(colour[i:i + 2], 16) for i in (1, 3, 5))
        rect(lx, y + 13.5, 6, 6, fill=hexcol)
        text(lx + 9, y + 13, label, f)
        lx += tw(label, f) + 24
    return y + 21


# ---------------------------------------------------------------- scenes
def scene_base(x, y, w, h, sky=SKY):
    rect(x, y, w, h, fill=sky)


def sc_spain(x, y, w, h):
    """Hemicycle seat chart: 350 seats by party, big bloc number inside."""
    import math
    scene_base(x, y, w, h)
    rect(x, y + h - 10, w, 10, fill=SAND)
    cx, cy = x + w / 2, y + h - 12
    # angular fractions along the arc, left to right: PSOE, others, Vox, PP
    bands = [(0.331, (192, 39, 45)), (0.474, (150, 140, 118)),
             (0.623, (63, 122, 58)), (1.001, (29, 78, 137))]
    for row in range(5):
        r = 34 + row * 10.5
        n = int(r * 1.9)
        for i in range(n + 1):
            f = i / n
            ang = math.pi * (1 - f)
            px, py = cx + r * math.cos(ang), cy - r * math.sin(ang)
            if py < y + 3:
                continue
            col = bands[-1][1]
            for lim, c in bands:
                if f < lim:
                    col = c
                    break
            ellipse(px, py, 3.1, 3.1, fill=col)
    ellipse(cx, cy - 19, 32, 24, fill=SKY)
    text(cx, cy - 34, "184", F(SERIF_B, 31), fill=NAVY, anchor="ma")
    text(cx, cy - 12, "PP + VOX SEATS", F(SANS_B, 7.5), fill=RED, anchor="ma")
    rect(x + w * 0.47, y + 3, 15, 10, fill=(198, 40, 45))
    rect(x + w * 0.47, y + 6.5, 15, 3, fill=(240, 190, 60))



def sc_hormuz(x, y, w, h):
    scene_base(x, y, w, h, sky=(250, 196, 120))
    ellipse(x + w * 0.82, y + 16, 13, 13, fill=(244, 120, 60))
    rect(x, y + h * 0.52, w, h * 0.48, fill=SEA)
    hx = x + w * 0.16
    poly([(hx, y + h * 0.62), (hx + w * 0.52, y + h * 0.62), (hx + w * 0.46, y + h * 0.78),
          (hx + 6, y + h * 0.78)], fill=(38, 44, 54))
    rect(hx + w * 0.36, y + h * 0.47, w * 0.09, h * 0.15, fill=(238, 232, 214))
    for ci, ccol in enumerate([(70, 110, 160), (190, 90, 50), (80, 140, 90), (200, 160, 60)]):
        rect(hx + 10 + ci * 17, y + h * 0.50, 15, 6, fill=ccol)
        rect(hx + 10 + (ci % 3) * 17, y + h * 0.545, 15, 6, fill=ccol)
    for wi in range(5):
        wx = x + 12 + wi * (w / 5)
        poly([(wx, y + h * 0.86), (wx + 9, y + h * 0.80), (wx + 18, y + h * 0.86),
              (wx + 9, y + h * 0.90)], fill=(120, 170, 200))
    poly([(hx + w * 0.44, y + h * 0.47), (hx + w * 0.47, y + h * 0.30),
          (hx + w * 0.50, y + h * 0.47)], fill=(230, 110, 40))
    mx, my = x + w * 0.80, y + h * 0.70
    ellipse(mx, my, 9, 9, fill=(30, 30, 34))
    for dx, dy in [(-13, 0), (13, 0), (0, -13), (0, 13), (-9, -9), (9, -9), (-9, 9), (9, 9)]:
        line(mx, my, mx + dx, my + dy, fill=(30, 30, 34), width=2)


def sc_zelensky(x, y, w, h):
    """Two fields split by a dashed contact line, a dove on the line."""
    rect(x, y, w * 0.55, h, fill=(86, 148, 208))
    rect(x, y + h * 0.5, w * 0.55, h * 0.5, fill=(240, 200, 70))
    rect(x + w * 0.55, y, w * 0.45, h, fill=(148, 132, 128))
    rect(x + w * 0.55, y + h * 0.5, w * 0.45, h * 0.5, fill=(168, 92, 84))
    rect(x, y + h - 12, w, 12, fill=(104, 122, 84))
    lx = x + w * 0.55
    seg = 7
    yy = y + 4
    while yy < y + h - 14:
        line(lx, yy, lx, min(yy + seg, y + h - 12), fill=(255, 255, 255), width=2.5)
        yy += seg + 5
    cx, cy = lx, y + h * 0.44
    ellipse(cx, cy, 11, 6.5, fill=(255, 255, 255))
    ellipse(cx + 12, cy - 4, 4.5, 4, fill=(255, 255, 255))
    poly([(cx - 11, cy), (cx - 19, cy - 3), (cx - 12, cy + 3)], fill=(255, 255, 255))
    poly([(cx - 2, cy - 5), (cx + 5, cy - 13), (cx + 7, cy - 4)], fill=(238, 232, 214))
    line(cx + 16, cy - 5, cx + 23, cy - 8, fill=GREEN, width=2)
    ellipse(cx + 24, cy - 8, 2.2, 2.2, fill=GREEN)


def sc_taiwan(x, y, w, h):
    scene_base(x, y, w, h)
    rect(x, y + h - 14, w, 14, fill=(178, 196, 170))
    tx = x + w * 0.44
    for i, wd in enumerate([26, 22, 18, 14, 10]):
        rect(tx - wd / 2, y + 16 + i * 13, wd, 12, fill=NAVY2)
    rect(tx - 2, y + 4, 4, 12, fill=NAVY)
    rect(x + w * 0.10, y + h - 42, 54, 28, fill=(255, 253, 246), outline=NAVY, width=1.5)
    line(x + w * 0.10 + 12, y + h - 30, x + w * 0.10 + 23, y + h - 19, fill=RED, width=3)
    line(x + w * 0.10 + 23, y + h - 19, x + w * 0.10 + 44, y + h - 40, fill=RED, width=3)
    for i, c in enumerate([(29, 78, 137), (63, 122, 58), (29, 78, 137), (179, 39, 30)]):
        ellipse(x + w * 0.68 + i * 20, y + h - 30, 6, 9, fill=c)
    for i, bh in enumerate([30, 42, 24, 36]):
        rect(x + 8 + i * 16, y + h - 14 - bh, 12, bh, fill=NAVY2)
        rect(x + 11 + i * 16, y + h - 14 - bh + 5, 3, 4, fill=(240, 220, 150))
        rect(x + 11 + i * 16, y + h - 14 - bh + 13, 3, 4, fill=(240, 220, 150))


def sc_generic(kind, x, y, w, h):
    """Small iconic strips for the mid cards."""
    skies = {"night": (24, 34, 58), "dusk": (240, 178, 120)}
    sky = skies.get(kind, SKY)
    scene_base(x, y, w, h, sky=sky)
    cx, cy = x + w / 2, y + h / 2
    if kind == "melbourne":
        for i, bh in enumerate([16, 24, 19, 28, 14]):
            rect(x + 14 + i * 22, y + h - 6 - bh, 15, bh, fill=NAVY2)
        rect(x + w - 42, y + 5, 20, 12, fill=(20, 60, 140))
        ellipse(x + w - 36, y + 9, 2.5, 2.5, fill=(255, 255, 255))
    elif kind == "herzliya":
        rect(x + 20, y + h - 12, w - 40, 5, fill=NAVY)
        rect(x + 30, y + 10, 8, h - 22, fill=(238, 232, 214))
        rect(x + w - 38, y + 10, 8, h - 22, fill=(238, 232, 214))
        line(cx - 16, cy, cx - 4, cy, fill=RED, width=2.5)
        line(cx + 4, cy, cx + 16, cy, fill=RED, width=2.5)
    elif kind == "moebye":
        poly([(x + 16, y + h - 8), (x + 40, y + 8), (x + 64, y + h - 8)], fill=(150, 90, 60))
        rect(x + 24, y + h - 20, 32, 12, fill=(238, 220, 180))
        poly([(x + w - 58, y + 8), (x + w - 40, y + 13), (x + w - 58, y + 18)], fill=(38, 44, 54))
    elif kind == "kunar":
        rect(x + 16, y + 12, 46, h - 18, fill=(238, 232, 214), outline=NAVY)
        poly([(x + 12, y + 12), (x + 39, y + 3), (x + 66, y + 12)], fill=RED)
        for dx, dy in [(0, -8), (7, -5), (8, 3), (-8, 3), (-7, -5)]:
            line(x + w - 42 + dx, y + 14 + dy, x + w - 42 + dx * 1.7, y + 14 + dy * 1.7,
                 fill=(230, 130, 30), width=2)
        ellipse(x + w - 42, y + 14, 4.5, 4.5, fill=(230, 130, 30))
    elif kind == "kyiv":
        for i in range(7):
            ellipse(x + 16 + i * 26, y + 8 + (i % 3) * 5, 1.6, 1.6, fill=(255, 255, 255))
        poly([(x + w * 0.55, y + 12), (x + w * 0.62, y + 18), (x + w * 0.55, y + 24),
              (x + w * 0.50, y + 18)], fill=(220, 225, 235))
        rect(x + 14, y + h - 12, w - 28, 6, fill=(52, 66, 92))
    elif kind == "riyadh":
        line(x + 18, y + h - 6, cx, y + 10, fill=RED, width=2)
        line(cx, y + 10, x + w - 18, y + h - 6, fill=RED, width=2)
        ellipse(cx, y + 12, 5, 5, fill=(230, 130, 30))
        rect(cx - 14, y + h - 16, 28, 10, fill=NAVY)
    elif kind == "bern":
        rect(x + 16, y + 7, 22, 22, fill=(198, 40, 45))
        rect(x + 24.5, y + 11, 5, 14, fill=(255, 255, 255))
        rect(x + 20, y + 15.5, 14, 5, fill=(255, 255, 255))
        for i in range(3):
            rect(x + 52 + i * 30, y + h - 18, 22, 12, fill=(255, 253, 246), outline=NAVY)
    elif kind == "bologna":
        rect(x + 14, y + 5, w - 28, h - 10, fill=(178, 84, 52))
        line(cx, y + 5, cx, y + h - 5, fill=(255, 255, 255), width=1.5)
        line(x + 14, cy, x + w - 14, cy, fill=(255, 255, 255), width=1)
        ellipse(x + w - 42, y + 9, 4.5, 4.5, fill=(214, 226, 90))
        gx, gy = x + 22, y + 7
        poly([(gx, gy), (gx + 12, gy), (gx + 10, gy + 8), (gx + 2, gy + 8)], fill=(232, 184, 60))
        line(gx + 6, gy + 8, gx + 6, gy + 12, fill=(232, 184, 60), width=2)
        line(gx + 2, gy + 13, gx + 10, gy + 13, fill=(232, 184, 60), width=2)
    elif kind == "kohlu":
        poly([(x + 6, y + h - 6), (x + 44, y + 6), (x + 82, y + h - 6)], fill=(110, 100, 92))
        poly([(x + 62, y + h - 6), (x + 104, y + 10), (x + 146, y + h - 6)], fill=(128, 116, 104))
        rect(x + w - 66, y + h - 20, 30, 13, fill=(38, 44, 54))
        poly([(x + w - 66, y + h - 20), (x + w - 51, y + h - 27), (x + w - 36, y + h - 20)],
             fill=(20, 24, 30))
        rect(x + w - 108, y + h - 15, 22, 9, fill=NAVY2)
        rect(x + w - 104, y + h - 19, 14, 5, fill=(238, 232, 214))
        ellipse(x + w - 100, y + h - 6, 3, 3, fill=(30, 30, 34))
        ellipse(x + w - 92, y + h - 6, 3, 3, fill=(30, 30, 34))
    elif kind == "lusail":
        rect(x, y, w, h, fill=(24, 34, 58))
        for fx in [0.16, 0.84]:
            px = x + w * fx
            line(px, y + h - 12, px, y + 6, fill=(200, 205, 215), width=2)
            for s in range(3):
                ellipse(px - 5 + s * 5, y + 6, 2.2, 2.2, fill=(255, 244, 190))
            poly([(px - 8, y + 9), (px + 8, y + 9), (px + 20, y + h - 12),
                  (px - 20, y + h - 12)], fill=(70, 76, 92))
        rect(x, y + h - 12, w, 12, fill=(52, 96, 60))
        poly([(x + 10, y + h - 4), (x + w * 0.5, y + h - 10), (x + w - 10, y + h - 4),
              (x + w - 10, y + h - 1), (x + 10, y + h - 1)], fill=(40, 44, 54))
        for i in range(4):
            for j in range(2):
                rect(x + w - 34 + i * 5, y + 6 + j * 5, 5, 5,
                     fill=(255, 255, 255) if (i + j) % 2 == 0 else (26, 26, 26))
        line(x + w - 34, y + 5, x + w - 34, y + 18, fill=(200, 205, 215), width=1.5)
    elif kind == "taipei":
        poly([(cx - 7, y + 5), (cx + 3, y + 3), (cx + 8, y + 12), (cx + 4, y + 24),
              (cx - 3, y + h - 6), (cx - 8, y + 18)], fill=(120, 158, 120))
        for i, (dx, dy) in enumerate([(-4, 10), (2, 8), (-3, 17), (3, 16), (-1, 24)]):
            ellipse(cx + dx, y + dy, 2.4, 2.4,
                    fill=(29, 78, 137) if i % 2 == 0 else (63, 122, 58))
        rect(x + 18, y + 8, 26, 12, fill=(255, 253, 246), outline=NAVY)
        line(x + 22, y + 14, x + 40, y + 14, fill=RED, width=2)
        rect(x + w - 44, y + h - 20, 26, 12, fill=(255, 253, 246), outline=NAVY)
        line(x + w - 40, y + h - 14, x + w - 22, y + h - 14, fill=NAVY, width=2)
    elif kind == "kamchatka":
        poly([(x + 20, y + h - 6), (cx, y + 6), (x + w - 20, y + h - 6)], fill=(110, 100, 92))
        poly([(cx - 9, y + 15), (cx, y + 6), (cx + 9, y + 15), (cx + 3, y + 18),
              (cx - 3, y + 18)], fill=(255, 255, 255))
        line(x + 8, y + h - 4, x + w - 8, y + h - 4, fill=(70, 120, 170), width=3)
    elif kind == "piura":
        for i in range(6):
            line(x + 18 + i * 26, y + 5, x + 13 + i * 26, y + 14, fill=(70, 110, 160), width=2)
        rect(x + 22, y + h - 20, 26, 13, fill=(238, 220, 180), outline=NAVY)
        rect(x + w - 52, y + h - 17, 24, 10, fill=(238, 220, 180), outline=NAVY)
        rect(x, y + h - 8, w, 8, fill=(110, 160, 200))
    elif kind == "cygnus":
        rect(x, y, w, h, fill=(24, 34, 58))
        for i in range(9):
            ellipse(x + 14 + i * 24, y + 6 + (i % 4) * 4, 1.5, 1.5, fill=(255, 255, 255))
        poly([(cx - 6, y + 6), (cx + 6, y + 6), (cx + 4, y + h - 16), (cx - 4, y + h - 16)],
             fill=(238, 232, 214))
        ellipse(cx, y + 13, 3, 3, fill=NAVY)
        poly([(cx - 4, y + h - 16), (cx, y + h - 4), (cx + 4, y + h - 16)], fill=(230, 130, 30))
        rect(x + 16, y + h - 10, 22, 5, fill=NAVY2)
        rect(x + w - 40, y + h - 13, 24, 8, fill=NAVY2)
    elif kind == "gaza":
        rect(x + 18, y + 10, 40, h - 16, fill=(238, 232, 214), outline=NAVY)
        rect(x + 33, y + 15, 10, 16, fill=(198, 40, 45))
        rect(x + 30, y + 20.5, 16, 5, fill=(198, 40, 45))
        rect(x + w - 46, y + h - 14, 30, 8, fill=NAVY2)
    else:
        rect(x + 14, y + h - 10, w - 28, 4, fill=NAVY2)


HERO_SCENES = {"spain": sc_spain, "hormuz": sc_hormuz, "zelensky": sc_zelensky}


# ---------------------------------------------------------------- map
LAND = [
    [(0.02, 0.20), (0.09, 0.09), (0.19, 0.06), (0.26, 0.11), (0.285, 0.20),
     (0.25, 0.29), (0.265, 0.37), (0.21, 0.41), (0.165, 0.35), (0.10, 0.37), (0.05, 0.30)],
    [(0.235, 0.45), (0.30, 0.43), (0.335, 0.51), (0.315, 0.63), (0.275, 0.79),
     (0.245, 0.72), (0.225, 0.56)],
    [(0.435, 0.33), (0.52, 0.285), (0.585, 0.335), (0.575, 0.46), (0.535, 0.61),
     (0.50, 0.73), (0.46, 0.67), (0.44, 0.49)],
    [(0.435, 0.13), (0.50, 0.07), (0.565, 0.10), (0.575, 0.20), (0.52, 0.285),
     (0.465, 0.27), (0.44, 0.20)],
    [(0.565, 0.09), (0.70, 0.05), (0.86, 0.09), (0.905, 0.21), (0.85, 0.30),
     (0.815, 0.41), (0.75, 0.52), (0.705, 0.45), (0.65, 0.50), (0.605, 0.40),
     (0.575, 0.26), (0.56, 0.16)],
    [(0.825, 0.63), (0.90, 0.60), (0.925, 0.68), (0.875, 0.75), (0.83, 0.71)],
]


def in_land(px, py):
    for shape in LAND:
        inside = False
        j = len(shape) - 1
        for i in range(len(shape)):
            xi, yi = shape[i]
            xj, yj = shape[j]
            if (yi > py) != (yj > py) and px < (xj - xi) * (py - yi) / (yj - yi) + xi:
                inside = not inside
            j = i
        if inside:
            return True
    return False


def draw_map(x, y, w, h):
    rect(x, y, w, h, fill=NAVY2, outline=LINE)
    for shape in LAND:
        poly([(x + fx * w, y + fy * h) for fx, fy in shape], fill=SAND)
    for n, (fx, fy) in PINS.items():
        px, py = x + fx * w, y + fy * h
        ellipse(px, py, 7.5, 7.5, fill=RED, outline=(255, 255, 255), width=1.2)
        f = F(SANS_B, 8 if n < 10 else 7)
        text(px, py - 0.5, str(n), f, fill=(255, 255, 255), anchor="ma")


# ---------------------------------------------------------------- layout
def counts_line():
    stories = HEROES + MIDS
    regions, fields = [], []
    for s in stories:
        if s["region"] not in regions:
            regions.append(s["region"])
        if s["field"] not in fields:
            fields.append(s["field"])
    for place, txt, region, field in BRIEFS:
        if region not in regions:
            regions.append(region)
        if field not in fields:
            fields.append(field)
    total = len(stories) + len(BRIEFS)
    return total, regions, fields


def header(total, regions, fields):
    rect(0, 0, 1024, 27, fill=NAVY)
    text(14, 6, "THE WORLD IN ONE DAY", F(SANS_B, 12.5), fill=(255, 255, 255))
    right = (f"{total} DATED STORIES - {len(regions)} REGIONS - "
             f"{len(fields)} FIELDS - EVERY ONE FROM TODAY")
    text(1010, 7.5, right, F(SANS_B, 10), fill=(255, 255, 255), anchor="ra")
    text(512, 33, "Sunday 29 November 2026", F(SERIF_B, 52), anchor="ma")
    text(512, 92, "Spain's right wins a majority - Zelensky offers a front-line "
                  "ceasefire - Iran says tankers hit mines off Hormuz",
         F(SERIF_I, 15), fill=RED, anchor="ma")
    # numbers strip: big numerals, short labels
    y = 108
    rect(14, y, 996, 60, fill=NAVY)
    cw = 996 / 6
    for i, (num, label) in enumerate(NUMBERS):
        cx = 14 + cw * i + cw / 2
        text(cx, y + 3, num, F(SERIF_B, 33), fill=(255, 255, 255), anchor="ma")
        text(cx, y + 43, label.upper(), F(SANS_B, 8), fill=(196, 208, 224), anchor="ma")
        if i:
            line(14 + cw * i, y + 6, 14 + cw * i, y + 54, fill=NAVY2, width=1)
    # region chips
    y = 174
    text(14, y + 2, "STORIES BY REGION", F(SANS_B, 8.5), fill=MUTED)
    cx = 112
    reg_counts = {}
    for s in HEROES + MIDS:
        reg_counts[s["region"]] = reg_counts.get(s["region"], 0) + 1
    for place, txt, region, field in BRIEFS:
        reg_counts[region] = reg_counts.get(region, 0) + 1
    chip_colours = [(20, 38, 63), (140, 40, 36), (63, 110, 60), (150, 96, 30),
                    (90, 60, 130), (30, 110, 120), (120, 120, 40), (160, 60, 90),
                    (70, 90, 150), (100, 70, 40), (50, 130, 90)]
    for i, r in enumerate(regions):
        label = f"{r} {reg_counts.get(r, 0)}"
        f = F(SANS_B, 7.5)
        wch = tw(label, f) + 9
        if cx + wch > 1010:
            break
        rect(cx, y, wch, 15, fill=chip_colours[i % len(chip_colours)])
        text(cx + 5, y + 3.5, label, f, fill=(255, 255, 255))
        cx += wch + 4
    # timeline
    y = 194
    rect(14, y, 996, 16, fill=(238, 232, 214))
    text(20, y + 3, "SUNDAY IN UTC", F(SANS_B, 9), fill=NAVY)
    cx = 108
    f = F(SANS, 9.5)
    for t, label in TIMELINE:
        s = f"{t} {label}"
        text(cx, y + 3, s, f)
        cx += tw(s, f) + 16
    return 216


def hero_card(x, y, w, h, story, n):
    rect(x, y, w, h, fill=CARD, outline=LINE)
    HERO_SCENES[story["scene"]](x + 1, y + 1, w - 2, 92)
    banner(x + 1, y + 93, w - 2, story["banner"], right=story["source"], size=10)
    num_circle(x + 15, y + 14, n, r=11)
    ty = y + 98
    text(x + 10, ty, f"{story['place']} - {story['field']}", F(SANS_B, 10), fill=RED)
    tag_chip(x + w - 10 - (tw(story["tag"], F(SANS_B, 8.5)) + 10), ty - 2, story["tag"])
    ty += 14
    ty = para(x + 10, ty, story["headline"], F(SERIF_B, 18), w - 20, 18.5, max_lines=2)
    ty += 2
    text(x + 10, ty, "WHY IT MATTERS", F(SANS_B, 7.5), fill=RED)
    ty = para(x + 10, ty + 9, story["why"], F(SERIF_I, 11), w - 20, 12,
              fill=RED, max_lines=2)
    ty += 3
    para(x + 10, ty, story["body"], F(SANS, 9.3), w - 20, 10.5, max_lines=3)
    if story.get("bar"):
        bar_graphic(x + 10, y + h - 26, w - 20, story["bar"])
    else:
        text(x + 10, y + h - 14, "SOURCES: " + story["source"], F(SANS_B, 8), fill=MUTED)


def mid_card(x, y, w, h, story, n):
    rect(x, y, w, h, fill=CARD, outline=LINE)
    sc_generic(story["scene"], x + 1, y + 1, w - 2, 36)
    banner(x + 1, y + 37, w - 2, story["banner"], right=story["source"], size=9.5,
           left_pad=27)
    num_circle(x + 13, y + 11, n, r=9)
    ty = y + 42
    text(x + 8, ty, f"{story['place']} - {story['field']}", F(SANS_B, 8.5), fill=RED)
    tag_chip(x + w - 8 - (tw(story["tag"], F(SANS_B, 8.5)) + 10), ty - 2, story["tag"])
    ty += 11
    ty = para(x + 8, ty, story["headline"], F(SERIF_B, 12.5), w - 16, 13, max_lines=2)
    para(x + 8, ty + 1, story["body"], F(SANS, 8.8), w - 16, 10, max_lines=3)


def briefs_and_footer(y):
    text(14, y, "ALSO ON SUNDAY 29 NOVEMBER - MORE DATED STORIES, BY REGION",
         F(SANS_B, 11), fill=NAVY)
    line(14, y + 16, 1010, y + 16, fill=NAVY, width=1.5)
    cols = 3
    per = (len(BRIEFS) + cols - 1) // cols
    colw = 996 / cols
    f_num = F(SANS_B, 9.5)
    top = y + 22
    for c in range(cols):
        cx = 14 + c * colw
        for r in range(per):
            idx = c * per + r
            if idx >= len(BRIEFS):
                break
            place, txt, region, field = BRIEFS[idx]
            n = len(HEROES) + len(MIDS) + idx + 1
            yy = top + r * 9.6
            text(cx, yy, f"{n}", f_num, fill=RED)
            lead = f"{field} - {place}: "
            size = 8.8
            while size > 7.2 and (tw(lead, F(SANS_B, size)) +
                                  tw(txt, F(SANS, size))) > colw - 28:
                size -= 0.4
            text(cx + 20, yy, lead, F(SANS_B, size))
            text(cx + 20 + tw(lead, F(SANS_B, size)), yy, txt, F(SANS, size))
    fy = top + per * 9.6 + 5
    rect(14, fy, 996, 1024 - fy - 10, fill=(255, 253, 246), outline=RED, width=1.5)
    rect(22, fy + 5, 92, 14, fill=RED)
    text(29, fy + 7.5, "DATE CHECK", F(SANS_B, 9.5), fill=(255, 255, 255))
    text(122, fy + 7, "HOW WE KNOW, AND WHAT WE LEFT OUT", F(SANS_B, 9.5), fill=RED)
    px = 468
    for lab in ["CONFIRMED", "OFFICIAL", "REPORTED", "CLAIM", "TODAY"]:
        px += tag_chip(px, fy + 5, lab) + 5
    text(px + 3, fy + 7.5, "= the tag on every card", F(SANS_I, 8.5), fill=MUTED)
    para(22, fy + 24, DATE_CHECK, F(SANS, 9), 980, 10.5)
    return fy


def main():
    total, regions, fields = counts_line()
    y = header(total, regions, fields)
    hw = (996 - 16) / 3
    for i, story in enumerate(HEROES):
        hero_card(14 + i * (hw + 8), y, hw, 234, story, i + 1)
    y += 240
    mw = (996 - 24) / 4
    mh = 106
    for r in range(2):
        for c in range(4):
            idx = r * 4 + c
            mid_card(14 + c * (mw + 8), y + r * (mh + 4), mw, mh, MIDS[idx], 4 + idx)
    y += 2 * (mh + 4) + 1
    # third mid row: 3 cards + a full-height map panel
    mh3 = 128
    for c in range(3):
        idx = 8 + c
        mid_card(14 + c * (mw + 8), y, mw, mh3, MIDS[idx], 4 + idx)
    mx = 14 + 3 * (mw + 8)
    rect(mx, y, mw, mh3, fill=CARD, outline=LINE)
    text(mx + 8, y + 5, "WHERE IT HAPPENED", F(SANS_B, 9.5), fill=NAVY)
    text(mx + 8, y + 17, "pins = pictured stories 1-14", F(SANS_I, 8.5), fill=MUTED)
    draw_map(mx + 6, y + 29, mw - 12, mh3 - 35)
    y += mh3 + 6
    briefs_and_footer(y)
    out = img.resize((1024, 1024), Image.LANCZOS)
    out = out.quantize(colors=256, method=Image.MEDIANCUT)
    dest = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    out.save(dest, optimize=True)
    print("wrote", dest, os.path.getsize(dest), "bytes;",
          total, "stories,", len(regions), "regions,", len(fields), "fields")


if __name__ == "__main__":
    main()
