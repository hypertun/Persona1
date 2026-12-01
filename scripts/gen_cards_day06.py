#!/usr/bin/env python3
"""gen_cards_day06.py — Day-6 cards (the WC2OpenAPI story).

Reused: every_video.png, badge, end_overlay. The outro beat becomes a
repo CTA card (star the repo) — the end-face overlay carries the bio CTA.
"""
from PIL import Image, ImageDraw, ImageFont
import os

W, H = 1080, 1920
SLATE950, CYAN, VIOLET, WHITE, SLATE300 = "#020617", "#22d3ee", "#8b5cf6", "#f8fafc", "#cbd5e1"
OUT = "output/assembly_cards/day06"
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

def save(img, name):
    img.save(f"{OUT}/{name}")
    print(f"  ✓ {name}")

print("day06 cards:")
# hook 1 — "I turned an AI webchat into an OpenAI-compatible API."
img, d = base()
center(d, 660, "I turned an AI webchat", 100, WHITE)
center(d, 840, "into an API.", 160, CYAN)
save(img, "hook_1.png")

# hook 2 — "It's open source. Link in bio."
img, d = base()
center(d, 700, "OPEN SOURCE.", 190, CYAN)
rule(d, 990)
center(d, 1080, "link in bio", 100, WHITE)
save(img, "hook_2.png")

# hero — "this is how WC2OpenAPI was born"
img, d = base()
center(d, 560, "Ivan Yeo", 150, WHITE)
rule(d, 780)
center(d, 880, "WC2OpenAPI", 110, CYAN)
center(d, 1040, "the story", 64, SLATE300)
save(img, "hero_d6.png")

# problem — "a webchat with real AI behind it, but no API to call it with"
img, d = base()
center(d, 620, "real AI behind it.", 120, WHITE)
center(d, 820, "no API to call it.", 120, CYAN)
save(img, "problem.png")

# solution — "one endpoint, OpenAI-compatible — any client that speaks OpenAI works"
img, d = base()
center(d, 560, "one endpoint.", 150, CYAN)
rule(d, 810)
center(d, 910, "OpenAI-compatible", 100, WHITE)
center(d, 1060, "if your client speaks OpenAI,", 56, SLATE300)
center(d, 1150, "it can speak to this.", 56, SLATE300)
save(img, "solution.png")

# works — "same requests, same responses — tools you already use"
img, d = base()
center(d, 620, "same requests.", 120, WHITE)
center(d, 810, "same responses.", 120, WHITE)
rule(d, 1040)
center(d, 1130, "works with the tools you already use", 56, CYAN)
save(img, "works.png")

# conviction — "don't wait for permission, build the interface"
img, d = base()
center(d, 620, "don't wait for permission.", 96, WHITE)
center(d, 830, "build the interface.", 130, CYAN)
save(img, "conviction.png")

# repo CTA — "star the repo, WC2OpenAPI on github"
img, d = base()
center(d, 560, "WC2OpenAPI", 160, CYAN)
rule(d, 820)
center(d, 920, "github.com/hypertun", 76, WHITE)
center(d, 1070, "open source — go use it", 64, SLATE300)
save(img, "repo_cta.png")

print("✅ day06 card set complete")
