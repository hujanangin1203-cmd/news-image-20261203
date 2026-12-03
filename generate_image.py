#!/usr/bin/env python3
"""
Sum up 3 December's world news in one image — make.fun bounty
https://make.fun/bounty/news-image-20261203

Deterministic, no network, stdlib + Pillow only.
Writes the same PNG bytes on every run to output/entry.png
(and to /output/entry.png when that directory exists, as the
bounty brief specifies /output/entry.png).

Stories verified from Reuters / AP / BBC / Al Jazeera / Just Security
search results for Thursday 3 December 2026. See SOURCES.md.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (247, 245, 240)
INK = (17, 24, 39)
MUTED = (75, 85, 99)
RED = (193, 39, 45)
BLUE = (29, 78, 216)
TEAL = (13, 148, 136)
AMBER = (180, 83, 9)
PURPLE = (109, 40, 217)
GREEN = (21, 128, 61)
CARD = (255, 255, 255)
LINE = (209, 213, 219)

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, max_w, fill, lh=None):
    lh = lh or int(fnt.size * 1.28)
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += lh
    return y


def tag(draw, x, y, label, color):
    f = font(BOLD, 20)
    w = int(draw.textlength(label, font=f)) + 22
    draw.rounded_rectangle([x, y, x + w, y + 32], radius=6, fill=color)
    draw.text((x + 11, y + 5), label, font=f, fill=(255, 255, 255))
    return x + w + 10


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # ---- Masthead ----
    d.rectangle([0, 0, W, 118], fill=(17, 24, 39))
    d.text((32, 18), "THE WORLD IN ONE DAY", font=font(BOLD, 52), fill=(255, 255, 255))
    d.text((32, 80), "THURSDAY  •  3 DECEMBER 2026", font=font(BOLD, 26), fill=(248, 113, 113))
    d.text((W - 32, 84), "6 STORIES  •  1 IMAGE", font=font(BOLD, 22), fill=(209, 213, 219), anchor="ra")

    # ---- Lead: Ukraine ----
    d.rounded_rectangle([24, 136, W - 24, 332], radius=14, fill=CARD, outline=LINE, width=2)
    d.rectangle([24, 136, 38, 332], fill=RED)
    tag(d, 58, 154, "UKRAINE", RED)
    # label on the right of the tag row
    d.text((W - 48, 152), "LEAD STORY", font=font(BOLD, 20), fill=MUTED, anchor="ra")
    d.text((58, 192), "Russian strikes kill 25 across", font=font(BOLD, 36), fill=INK)
    d.text((58, 234), "Ukraine; Kyiv mall hit, embassy hit", font=font(BOLD, 36), fill=INK)
    draw_wrapped(d, 58, 282, "Four killed in a Kyiv shopping centre, six at a Kharkiv bus station. Germany summons Russia's ambassador after its Kyiv embassy is damaged.",
                 font(REG, 21), W - 116, MUTED, lh=27)

    # ---- Grid: 4 stories, 2 x 2 ----
    stories = [
        ("IRAN", RED, "Tanker explodes on a mine",
         "in the Strait of Hormuz",
         "An oil tanker catches fire after hitting a sea mine leaving the strait. Brent crude nears $92 a barrel.",
         "Reuters"),
        ("ISRAEL", BLUE, "Eisenkot back on track",
         "to oust Netanyahu",
         "Allied lawmakers break with Bennett and open coalition talks with PM-elect Gadi Eisenkot.",
         "Reuters"),
        ("NEPAL", TEAL, "Flood missing declared dead",
         "as toll reaches 5,366",
         "Nearly 4,000 missing since August's floods are declared legally dead, almost doubling the toll.",
         "AP"),
        ("NVIDIA", PURPLE, "Huang faces Senate over",
         "AI chips reaching China",
         "Nvidia chief Jensen Huang testifies publicly on chips reaching China, after his lawyer contradicted him.",
         "Reuters / Al Jazeera"),
    ]
    gx, gy, cw, ch, gap = 24, 336, 476, 220, 16
    for i, (label, color, h1, h2, body, src) in enumerate(stories):
        x = gx + (i % 2) * (cw + gap)
        y = gy + (i // 2) * (ch + gap)
        d.rounded_rectangle([x, y, x + cw, y + ch], radius=12, fill=CARD, outline=LINE, width=2)
        d.rectangle([x, y, x + 10, y + ch], fill=color)
        tag(d, x + 26, y + 14, label, color)
        d.text((x + 26, y + 54), h1, font=font(BOLD, 27), fill=INK)
        d.text((x + 26, y + 86), h2, font=font(BOLD, 27), fill=INK)
        draw_wrapped(d, x + 26, y + 120, body, font(REG, 18), cw - 52, MUTED, lh=22)
        d.text((x + 26, y + ch - 24), "Source: " + src, font=font(BOLD, 16), fill=(107, 114, 128))

    # ---- Also today ----
    y0 = 804
    d.text((32, y0), "ALSO TODAY", font=font(BOLD, 24), fill=RED)
    d.line([32, y0 + 36, W - 32, y0 + 36], fill=LINE, width=2)
    cols = [
        ("USA", "Senate passes Epstein Files Act II; bill goes to Trump.", GREEN),
        ("RIYADH", "Houthi missile debris injures 4 in a Riyadh office tower.", AMBER),
        ("MAURITANIA", "Migrant boat sinks; 100+ feared dead off Mauritania.", BLUE),
    ]
    cx = 32
    col_w = 304
    for label, body, color in cols:
        d.text((cx, y0 + 48), label, font=font(BOLD, 20), fill=color)
        draw_wrapped(d, cx, y0 + 74, body, font(REG, 17), col_w, INK, lh=21)
        cx += col_w + 16

    # ---- Markets / diplomacy ticker ----
    d.rounded_rectangle([24, 920, W - 24, 958], radius=8, fill=(17, 24, 39))
    d.text((40, 932), "MARKETS:  Bitcoin below $53,000, down 12%  •  Denmark–France nuclear pact  •  Indonesia SOEs 1,000 → 70",
           font=font(BOLD, 15), fill=(255, 255, 255))

    # ---- Footer ----
    d.text((32, 974), "Sources: Reuters  •  AP  •  BBC  •  Al Jazeera  •  Just Security  —  3 Dec 2026",
           font=font(REG, 17), fill=MUTED)
    d.text((W - 32, 974), "Built in code — no AI images", font=font(REG, 17), fill=MUTED, anchor="ra")

    # ---- Write deterministically ----
    here = os.path.dirname(os.path.abspath(__file__))
    targets = [os.path.join(here, "output", "entry.png")]
    if os.path.isdir("/output"):
        targets.append("/output/entry.png")
    for path in targets:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        img.save(path, format="PNG", optimize=True)
    print("wrote " + targets[0])


if __name__ == "__main__":
    main()
