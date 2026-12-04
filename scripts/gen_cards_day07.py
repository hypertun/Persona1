#!/usr/bin/env python3
"""gen_cards_day07.py — Day-7 cards (NTUC case study: email-to-SAP, Cloud Run).

Reused: every_video.png, outro.png, badge, end_overlay.
"""
from PIL import Image, ImageDraw, ImageFont
import os

W, H = 1080, 1920
SLATE950, CYAN, VIOLET, WHITE, SLATE300 = "#020617", "#22d3ee", "#8b5cf6", "#f8fafc", "#cbd5e1"
OUT = "output/assembly_cards/day07"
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

def arrow_down(d, x, y_top, h, w, color=CYAN):
    d.rectangle([x - w//10, y_top, x + w//10, y_top + int(h*0.55)], fill=color)
    d.polygon([(x - w//2, y_top + int(h*0.5)),
               (x + w//2, y_top + int(h*0.5)),
               (x, y_top + h)], fill=color)

def save(img, name):
    img.save(f"{OUT}/{name}")
    print(f"  ✓ {name}")

print("day07 cards:")
# hook 1 — "Manual SAP order posting ate an entire team's day."
img, d = base()
center(d, 620, "ate an entire", 130, WHITE)
center(d, 810, "team's day.", 190, CYAN)
rule(d, 1100)
center(d, 1190, "manual SAP order posting", 60, SLATE300)
save(img, "hook_1.png")

# hook 2 — "We automated eighty percent of it, on Cloud Run."
img, d = base()
f = font(290)
bw = d.textlength("80%", font=f)
ah = int(f.size * 0.72)
total_w = bw + f.size*0.42 + ah
x0 = (W - total_w) / 2
d.text((x0, 620), "80%", font=f, fill=CYAN)
arrow_down(d, x0 + bw + f.size*0.42 + ah//2, 740, ah, int(f.size*0.5))
rule(d, 1050)
center(d, 1140, "automated", 100, WHITE)
center(d, 1290, "on Cloud Run", 84, CYAN)
save(img, "hook_2.png")

# hero — "this is the NTUC engagement"
img, d = base()
center(d, 560, "Ivan Yeo", 150, WHITE)
rule(d, 780)
center(d, 880, "the NTUC engagement", 84, CYAN)
center(d, 1020, "email to SAP, automated", 60, SLATE300)
save(img, "hero_d7.png")

# picture — "orders arrive by email, and a person re-types each one into SAP"
img, d = base()
center(d, 600, "orders arrive by email —", 90, WHITE)
center(d, 760, "a person re-types", 100, WHITE)
center(d, 910, "each one into SAP.", 100, WHITE)
save(img, "picture.png")

# treadmill — "That's not a job. That's a treadmill."
img, d = base()
center(d, 640, "That's not a job.", 120, WHITE)
center(d, 850, "That's a treadmill.", 130, CYAN)
rule(d, 1100)
center(d, 1190, "every re-typed field is a chance to be wrong", 52, SLATE300)
save(img, "treadmill.png")

# pipeline — "emails parsed, orders mapped, postings automated — on Cloud Run"
img, d = base()
center(d, 560, "email in.", 150, CYAN)
center(d, 800, "parsed · mapped · posted", 84, WHITE)
rule(d, 960)
center(d, 1050, "on Cloud Run", 76, CYAN)
center(d, 1170, "nothing to patch", 60, SLATE300)
save(img, "pipeline.png")

# result — "the remaining twenty percent became the whole job"
img, d = base()
center(d, 560, "80% automated.", 130, WHITE)
rule(d, 800)
center(d, 900, "the remaining 20%", 110, CYAN)
center(d, 1080, "became the whole job.", 84, WHITE)
save(img, "result.png")

print("✅ day07 card set complete")
