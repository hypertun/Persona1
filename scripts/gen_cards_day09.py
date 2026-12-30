#!/usr/bin/env python3
"""gen_cards_day09.py — Day-9 cards (Happy Hour Games case study).

Portal in React + Golang, plus a shipped mobile game in the same year.
Same design system: fit-checked (<=1000px), drawn arrows only, no glyph tofu.
Reused: every_video.png, outro.png, badge, end_overlay.
"""
from PIL import Image, ImageDraw, ImageFont
import os

W, H = 1080, 1920
SLATE950, CYAN, VIOLET, WHITE, SLATE300 = "#020617", "#22d3ee", "#8b5cf6", "#f8fafc", "#cbd5e1"
OUT = "output/assembly_cards/day09"
os.makedirs(OUT, exist_ok=True)
MAXW = 1000

def font(size, bold=True):
    for c, idx in [("/System/Library/Fonts/Helvetica.ttc", 1 if bold else 0),
                   ("/System/Library/Fonts/HelveticaNeue.ttc", 1 if bold else 0)]:
        try: return ImageFont.truetype(c, size, index=idx)
        except Exception: continue
    raise RuntimeError("no system font")

_tmp = ImageDraw.Draw(Image.new("RGB", (10, 10)))

def fit(text, size, maxw=MAXW):
    s = size
    while s > 24 and _tmp.textlength(text, font=font(s)) > maxw:
        s -= 4
    return s

def base():
    img = Image.new("RGB", (W, H), SLATE950)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 8], fill=CYAN)
    d.rectangle([0, 8, W, 12], fill=VIOLET)
    return img, d

def center(d, y, text, size, fill, maxw=MAXW):
    f = font(fit(text, size, maxw))
    d.text(((W - d.textlength(text, font=f)) / 2, y), text, font=f, fill=fill)
    return f

def rule(d, y):
    d.rectangle([W/2-160, y, W/2+160, y+8], fill=VIOLET)

def pill(d, cx, cy, text, size=64):
    f = font(size)
    tw = d.textlength(text, font=f)
    pad = 44
    d.rounded_rectangle([cx - tw/2 - pad, cy - size*0.72, cx + tw/2 + pad, cy + size*0.62],
                        radius=26, outline=CYAN, width=4)
    d.text((cx - tw/2, cy - size*0.58), text, font=f, fill=CYAN)

def save(img, name):
    img.save(f"{OUT}/{name}")
    print(f"  ✓ {name}")

print("day09 cards (HHG case study):")
# hook 1 — "Enterprise portal in React and Golang — and a mobile game in the same year."
img, d = base()
f1 = center(d, 560, "React + Golang", 150, WHITE)
rule(d, 810)
center(d, 900, "portal for a business", 62, SLATE300)
center(d, 1010, "AND", 72, VIOLET)
center(d, 1120, "a mobile game", 110, CYAN)
center(d, 1265, "in the same year", 72, WHITE)
save(img, "hook_1.png")

# hook 2 — "Same architect."
img, d = base()
center(d, 740, "Same architect.", 140, CYAN)
rule(d, 1010)
center(d, 1100, "one engagement", 64, WHITE)
save(img, "hook_2.png")

# hero — Happy Hour Games
img, d = base()
center(d, 560, "Ivan Yeo", 150, WHITE)
rule(d, 780)
center(d, 880, "Happy Hour Games", 110, CYAN)
center(d, 1050, "portal · mobile game", 62, SLATE300)
save(img, "hero_d9.png")

# two products
img, d = base()
center(d, 560, "Two products.", 150, WHITE)
rule(d, 800)
center(d, 890, "one had to be reliable", 70, SLATE300)
center(d, 1010, "one had to be fun", 70, CYAN)
center(d, 1140, "that people kept playing", 56, SLATE300)
save(img, "two.png")

# portal
img, d = base()
center(d, 560, "React in front.", 130, WHITE)
center(d, 750, "Golang behind.", 130, CYAN)
rule(d, 1000)
center(d, 1090, "typed · fast", 72, WHITE)
center(d, 1200, "boring in the best way", 64, SLATE300)
save(img, "portal.png")

# game
img, d = base()
center(d, 620, "shipped.", 200, CYAN)
rule(d, 900)
center(d, 990, "a mobile game", 84, WHITE)
center(d, 1110, "not a prototype in a repo", 60, SLATE300)
save(img, "game.png")

# discipline
img, d = base()
center(d, 520, "same discipline.", 120, WHITE)
rule(d, 760)
center(d, 850, "clear boundaries", 64, CYAN)
center(d, 960, "boring infrastructure", 64, CYAN)
center(d, 1070, "and shipping", 64, CYAN)
save(img, "discipline.png")

print("✅ day09 card set complete")
