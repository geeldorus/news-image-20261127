#!/usr/bin/env python3
"""Draw the 27 November 2026 world-news summary image (1024x1024 PNG).

Every shape is drawn with PIL primitives; no photos, no AI generation.
Run:  python3 draw.py  -> writes entry.png next to this file.
"""

import math
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (245, 241, 232)
NAVY = (16, 38, 63)
NAVY_LIGHT = (28, 56, 88)
GOLD = (232, 184, 75)
INK = (24, 30, 38)
GREY = (96, 104, 112)
WHITE = (255, 255, 255)
CARD = (255, 255, 255)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
F_BOLD = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
F_REG = os.path.join(FONT_DIR, "DejaVuSans.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, lines, x, y, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def storm_icon(d, x, y, s, color):
    # Cloud: three overlapping ellipses, then rain slashes and a bolt.
    d.ellipse([x + 6, y + 8, x + 44, y + 40], fill=color)
    d.ellipse([x + 28, y + 2, x + 66, y + 38], fill=color)
    d.ellipse([x + 52, y + 12, x + 88, y + 42], fill=color)
    d.rectangle([x + 8, y + 32, x + 86, y + 44], fill=color)
    bolt = [(x + 52, y + 44), (x + 40, y + 66), (x + 50, y + 66),
            (x + 42, y + 88), (x + 62, y + 60), (x + 52, y + 60)]
    d.polygon(bolt, fill=GOLD)
    for rx in (x + 10, x + 26, x + 78):
        d.line([rx, y + 56, rx - 6, y + 74], fill=color, width=5)


def market_icon(d, x, y, s, color):
    # Three rising bars and an upward arrow.
    bars = [(x + 8, 62, 18), (x + 36, 46, 18), (x + 64, 26, 18)]
    for bx, bh, bw in bars:
        d.rectangle([bx, y + 88 - bh, bx + bw, y + 88], fill=color)
    d.line([x + 6, y + 14, x + 34, y + 34, x + 58, y + 18, x + 88, y + 2],
           fill=GOLD, width=6)
    d.polygon([(x + 88, y + 2), (x + 72, y + 2), (x + 88, y + 16)],
              fill=GOLD)


def eu_icon(d, x, y, s, color):
    # Blue disc, ring of gold dots, white euro sign in the middle.
    d.ellipse([x + 4, y + 4, x + 92, y + 92], fill=color)
    cx, cy, r = x + 48, y + 48, 32
    for i in range(12):
        a = math.radians(i * 30 - 90)
        px, py = cx + r * math.cos(a), cy + r * math.sin(a)
        d.ellipse([px - 3.5, py - 3.5, px + 3.5, py + 3.5], fill=GOLD)
    f = font(F_BOLD, 34)
    d.text((cx, cy - 4), "\u20ac", font=f, fill=WHITE, anchor="mm")


def flags_icon(d, x, y, s, color):
    # Two small flags side by side: US stripes and Russian tricolour.
    fx, fy, fw, fh = x + 4, y + 18, 40, 26
    for i in range(7):
        stripe = (178, 34, 52) if i % 2 == 0 else WHITE
        d.rectangle([fx, fy + i * fh // 7, fx + fw, fy + (i + 1) * fh // 7],
                    fill=stripe)
    d.rectangle([fx, fy, fx + 17, fy + 13], fill=(30, 60, 140))
    gx, gy = x + 52, y + 18
    for i, c in enumerate([(255, 255, 255), (0, 57, 166), (213, 0, 50)]):
        d.rectangle([gx, gy + i * fh // 3, gx + fw, gy + (i + 1) * fh // 3],
                    fill=c)
    d.rectangle([fx, fy, fx + fw, fy + fh], outline=INK, width=2)
    d.rectangle([gx, gy, gx + fw, gy + fh], outline=INK, width=2)


def barrel_icon(d, x, y, s, color):
    # Oil barrel with two bands and a droplet.
    d.rounded_rectangle([x + 14, y + 8, x + 66, y + 88], radius=8, fill=color)
    d.rectangle([x + 14, y + 26, x + 66, y + 33], fill=(255, 255, 255))
    d.rectangle([x + 14, y + 62, x + 66, y + 69], fill=(255, 255, 255))
    d.ellipse([x + 68, y + 52, x + 90, y + 74], fill=GOLD)
    d.polygon([(x + 79, y + 40), (x + 68, y + 58), (x + 90, y + 58)],
              fill=GOLD)


def ballot_icon(d, x, y, s, color):
    # Ballot box with a paper slip and a green check mark.
    d.rounded_rectangle([x + 12, y + 34, x + 84, y + 88], radius=6,
                        fill=color)
    d.rectangle([x + 34, y + 34, x + 62, y + 40], fill=NAVY)
    d.polygon([(x + 40, y + 34), (x + 48, y + 8), (x + 60, y + 10),
               (x + 52, y + 34)], fill=WHITE, outline=INK)
    d.line([x + 16, y + 56, x + 30, y + 72, x + 52, y + 44],
           fill=GOLD, width=7)


STORIES = [
    {
        "tag": "1  \u00b7  USA \u2014 WEATHER",
        "accent": (46, 111, 163),
        "icon": storm_icon,
        "headline": "Storm hits Thanksgiving",
        "body": "Nor\u2019easter floods the US East Coast; about a million lose power and the Macy\u2019s parade is postponed.",
    },
    {
        "tag": "2  \u00b7  CHINA \u2014 MARKETS",
        "accent": (192, 57, 43),
        "icon": market_icon,
        "headline": "China pledges market support",
        "body": "Beijing vows stronger backing for stocks; Shanghai jumps 3% and the tech-heavy STAR 50 soars 12%.",
    },
    {
        "tag": "3  \u00b7  EUROPE \u2014 EU SUMMIT",
        "accent": (31, 78, 156),
        "icon": eu_icon,
        "headline": "EU delays \u20ac45bn Ukraine loan",
        "body": "Brussels summit ends early with no deal; leaders push the loan decision to December.",
    },
    {
        "tag": "4  \u00b7  USA \u2014 DIPLOMACY",
        "accent": (18, 130, 122),
        "icon": flags_icon,
        "headline": "Trump to Putin: pull back",
        "body": "Trump says he asked Putin to end military aggression across Europe to speed a Ukraine deal.",
    },
    {
        "tag": "5  \u00b7  ENERGY \u2014 OPEC",
        "accent": (176, 124, 30),
        "icon": barrel_icon,
        "headline": "US presses OPEC members to quit",
        "body": "Washington pushed Venezuela and Iraq to consider leaving OPEC to lift oil supply, sources say.",
    },
    {
        "tag": "6  \u00b7  NEW ZEALAND \u2014 POLITICS",
        "accent": (46, 134, 64),
        "icon": ballot_icon,
        "headline": "New Zealand hung parliament",
        "body": "Ruling coalition falls one seat short of a majority and must seek centrist support to govern.",
    },
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Header band -------------------------------------------------
    d.rectangle([0, 0, W, 150], fill=NAVY)
    d.rectangle([0, 150, W, 156], fill=GOLD)
    f_kicker = font(F_BOLD, 20)
    f_date = font(F_BOLD, 64)
    f_sub = font(F_REG, 20)
    d.text((W // 2, 24), "THE WORLD IN ONE PAGE", font=f_kicker,
           fill=GOLD, anchor="mt")
    d.text((W // 2, 52), "27 NOVEMBER 2026", font=f_date,
           fill=WHITE, anchor="mt")
    d.text((W // 2, 124), "FRIDAY  \u00b7  SIX STORIES FROM AROUND THE GLOBE",
           font=f_sub, fill=(200, 210, 220), anchor="mt")

    # ---- Story cards -------------------------------------------------
    margin, gutter = 24, 20
    cw = (W - 2 * margin - gutter) // 2
    ch = 236
    top0 = 172
    f_tag = font(F_BOLD, 17)
    f_head = font(F_BOLD, 25)
    f_body = font(F_REG, 19)

    for i, st in enumerate(STORIES):
        col, row = i % 2, i // 2
        x = margin + col * (cw + gutter)
        y = top0 + row * (ch + 16)
        d.rounded_rectangle([x, y, x + cw, y + ch], radius=12, fill=CARD)
        d.rounded_rectangle([x, y, x + cw, y + 8], radius=4,
                            fill=st["accent"])
        d.rectangle([x, y + 4, x + cw, y + 8], fill=st["accent"])
        # Icon panel on the left.
        ix, iy = x + 16, y + 52
        d.rounded_rectangle([ix, iy, ix + 104, iy + 104], radius=10,
                            fill=(238, 240, 243))
        st["icon"](d, ix + 4, iy + 6, 96, st["accent"])
        # Text on the right.
        tx = x + 136
        tw = cw - 136 - 18
        d.text((tx, y + 22), st["tag"], font=f_tag, fill=st["accent"])
        head_lines = wrap(d, st["headline"], f_head, tw)
        yy = draw_lines(d, head_lines, tx, y + 50, f_head, INK, 30)
        body_lines = wrap(d, st["body"], f_body, tw)
        draw_lines(d, body_lines, tx, yy + 8, f_body, GREY, 24)

    # ---- Bottom strip ------------------------------------------------
    d.rectangle([0, 946, W, H], fill=NAVY)
    d.rectangle([0, 946, W, 950], fill=GOLD)
    f_foot = font(F_BOLD, 20)
    f_src = font(F_REG, 17)
    d.text((W // 2, 966), "ALL SIX STORIES REPORTED ON 27 NOVEMBER 2026",
           font=f_foot, fill=WHITE, anchor="mt")
    d.text((W // 2, 994), "Sources: Reuters  \u00b7  Xinhua",
           font=f_src, fill=(180, 192, 204), anchor="mt")

    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
