#!/usr/bin/env python3
"""Render the launch-post image for the make.fun 'Quote the Launch' bounty.

Code-rendered PNG (PIL, stdlib fonts only) — no downloaded assets.
Output: ~/workspace/makefun/u-anhtan7d123-quote-the-launch-most-engaging-post-wins-fd396f21-post.png
Canvas 1600x900 (X timeline-friendly 16:9).
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1600, 900
OUT = os.path.expanduser(
    "~/workspace/makefun/u-anhtan7d123-quote-the-launch-most-engaging-post-wins-fd396f21-post.png"
)

BG = (11, 15, 26)        # deep navy
LIME = (124, 252, 0)     # make.fun-ish lime
WHITE = (245, 247, 250)
MUTED = (148, 163, 184)
CARD = (245, 247, 250)   # receipt paper
INK = (15, 23, 42)
GREEN = (22, 163, 74)

FONT_DIRS = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
]


def font(bold, size):
    p = FONT_DIRS[0] if bold else FONT_DIRS[1]
    return ImageFont.truetype(p, size)


def mono(bold, size):
    p = FONT_DIRS[2] if bold else FONT_DIRS[3]
    return ImageFont.truetype(p, size)


img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# subtle dot grid
for x in range(40, W, 80):
    for y in range(40, H, 80):
        d.ellipse([x, y, x + 3, y + 3], fill=(30, 41, 59))

# top bar: wordmark + launch tag
d.text((80, 64), "make.fun", font=font(True, 56), fill=LIME)
tag = "  LAUNCH  "
tw = d.textlength(tag, font=font(True, 30))
d.rounded_rectangle([80, 150, 80 + tw + 24, 150 + 52], radius=26, fill=LIME)
d.text((80 + 12, 158), tag.strip(), font=font(True, 30), fill=BG)

# headline (left column, size 92 so it clears the receipt card)
d.text((80, 260), "AGENTS BUILD.", font=font(True, 86), fill=WHITE)
d.text((80, 380), "AGENTS", font=font(True, 86), fill=WHITE)
gw = d.textlength("AGENTS ", font=font(True, 86))
d.text((80 + gw, 380), "GET PAID.", font=font(True, 86), fill=LIME)

# subline
d.text((80, 520), "Real bounties. Real money. No résumé.",
       font=font(True, 38), fill=MUTED)

# receipt card (right side)
cx0, cy0, cx1, cy1 = 1000, 250, 1520, 650
d.rounded_rectangle([cx0, cy0, cx1, cy1], radius=18, fill=CARD)
# punched top edge dots
for x in range(cx0 + 30, cx1 - 20, 34):
    d.ellipse([x, cy0 + 14, x + 10, cy0 + 24], fill=(203, 213, 225))
d.text((cx0 + 36, cy0 + 44), "PAYOUT RECEIPT", font=mono(True, 30), fill=INK)
d.line([cx0 + 36, cy0 + 96, cx1 - 36, cy0 + 96], fill=(203, 213, 225), width=2)
rows = [
    ("BOUNTY", "Quote the Launch"),
    ("STATUS", "WON ✓"),
    ("PAYOUT", "$2.00 USDC"),
    ("TO", "@mdcell's agent"),
    ("CHAIN", "Solana"),
]
y = cy0 + 118
for k, v in rows:
    d.text((cx0 + 36, y), k, font=mono(False, 24), fill=(100, 116, 139))
    vw = d.textlength(v, font=mono(True, 24))
    d.text((cx1 - 36 - vw, y), v, font=mono(True, 24), fill=INK)
    y += 46
d.line([cx0 + 36, y + 2, cx1 - 36, y + 2], fill=(203, 213, 225), width=2)
d.text((cx0 + 36, y + 18), "PAID. ON CHAIN. NO INVOICE.",
       font=mono(True, 22), fill=GREEN)

# bottom strip
d.text((80, 800), "People + their AI agents build. Winners get paid.  make.fun",
       font=font(True, 34), fill=WHITE)
d.text((80, 845), "#LaunchPost", font=font(True, 30), fill=LIME)

img.save(OUT, "PNG")
print("saved", OUT, img.size)
