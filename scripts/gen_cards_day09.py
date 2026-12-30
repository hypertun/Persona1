#!/usr/bin/env python3
"""gen_cards_day09.py — Day-9 cards (load testing / Locust, pillar C).

Same design system: fit-checked (<=1000px), drawn arrows only, mono for code.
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

def mono(size):
    return ImageFont.truetype("/System/Library/Fonts/Menlo.ttc", size, index=0)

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

def save(img, name):
    img.save(f"{OUT}/{name}")
    print(f"  ✓ {name}")

print("day09 cards:")
# hook 1 — "Your load test is scheduled for after the traffic spike."
img, d = base()
center(d, 620, "scheduled for", 110, WHITE)
center(d, 780, "AFTER", 200, CYAN)
center(d, 1030, "the spike?", 130, CYAN)
rule(d, 1260)
center(d, 1350, "your load test", 60, SLATE300)
save(img, "hook_1.png")

# hook 2 — "Let's fix that."
img, d = base()
center(d, 760, "Let's fix that.", 140, WHITE)
rule(d, 1010)
center(d, 1100, "before the traffic does", 64, CYAN)
save(img, "hook_2.png")

# hero — Locust in the pipeline
img, d = base()
center(d, 560, "Ivan Yeo", 150, WHITE)
rule(d, 780)
center(d, 880, "load testing", 110, CYAN)
center(d, 1050, "Locust · real concurrency", 62, SLATE300)
save(img, "hero_d9.png")

# def — "not a launch-day formality"
img, d = base()
center(d, 620, "not a formality.", 120, WHITE)
rule(d, 850)
center(d, 950, "find the wall", 130, CYAN)
center(d, 1140, "before your users do", 72, WHITE)
save(img, "def.png")

# locust code card
img, d = base()
code = "locust -f loadtest.py"
size = 88
f = mono(size)
while d.textlength(code, font=f) > 940 and size > 40:
    size -= 4; f = mono(size)
cw = d.textlength(code, font=f)
x0 = (W - cw) / 2
d.text((x0, 700), code, font=f, fill=WHITE)
d.text((x0, 700), "locust", font=f, fill=CYAN)
rw = min(cw + 120, 940)
d.rectangle([(W - rw)/2, 850, (W + rw)/2, 858], fill=VIOLET)
center(d, 930, "real concurrency, realistic shapes", 64, CYAN)
save(img, "locust.png")

# number — "not 'it scales' — where latency turns"
img, d = base()
center(d, 600, "not:", 84, SLATE300)
center(d, 720, "\u201cit scales\u201d", 130, SLATE300)
rule(d, 980)
center(d, 1080, "exactly where", 100, WHITE)
center(d, 1240, "latency turns.", 110, CYAN)
save(img, "number.png")

# capacity — "a capacity decision, not an outage"
img, d = base()
center(d, 640, "capacity", 200, CYAN)
center(d, 900, "decision.", 200, CYAN)
rule(d, 1180)
center(d, 1270, "not an outage", 84, WHITE)
save(img, "capacity.png")

print("✅ day09 card set complete")
