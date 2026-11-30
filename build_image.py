#!/usr/bin/env python3
"""Render the make.fun entry image: 29 November 2026 world news in one page.

Deterministic: same input text -> same PNG bytes. No network, no randomness.
Layout mirrors the 28 November entry (same masthead, lead, dark band, grid).
"""
from PIL import Image, ImageDraw, ImageFont
import os

W = H = 1024
BG = (248, 244, 236)
INK = (20, 19, 16)
RED = (163, 31, 31)
GOLD = (233, 196, 106)
LINE = (198, 190, 172)

FD = "/usr/share/fonts/truetype"
SERIF_B = f"{FD}/liberation/LiberationSerif-Bold.ttf"
SANS_B = f"{FD}/liberation/LiberationSans-Bold.ttf"
SANS = f"{FD}/liberation/LiberationSans-Regular.ttf"

def F(path, size):
    return ImageFont.truetype(path, size)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)
M = 42
CW = W - 2 * M

def wrap(text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def block_height(text, font, width, leading):
    return int(len(wrap(text, font, width)) * font.size * leading)

def text_block(x, y, text, font, fill=INK, width=CW, leading=1.18, align="left"):
    for line in wrap(text, font, width):
        if align == "center":
            d.text((x + (width - d.textlength(line, font=font)) / 2, y), line, font=font, fill=fill)
        else:
            d.text((x, y), line, font=font, fill=fill)
        y += int(font.size * leading)
    return y

def rule(y, weight=3, fill=INK):
    d.rectangle([M, y, W - M, y + weight], fill=fill)
    return y + weight

# ---------- masthead ----------
y = 24
rule(y, 5); y += 9; rule(y, 1); y += 14
text_block(M, y, "THE WORLD IN ONE IMAGE", F(SERIF_B, 58), width=CW, align="center", leading=1.0)
y += 62
f_date = F(SANS_B, 21)
d.text((M, y), "SUNDAY  ·  29 NOVEMBER 2026", font=f_date, fill=INK)
r = "THE DAY'S WORLD NEWS, SUMMED UP"
d.text((W - M - d.textlength(r, font=f_date), y), r, font=f_date, fill=INK)
y += 30
rule(y, 2); y += 13

# ---------- lead: Spain ----------
d.text((M, y), "SPAIN — THE DAY'S TOP STORY", font=F(SANS_B, 22), fill=RED)
y += 30
y = text_block(M, y, "Spain turns right: PP wins, Sánchez concedes after eight years",
               F(SERIF_B, 46), width=CW, leading=1.08)
y += 5
y = text_block(M, y,
    "The People's Party takes 134 seats and, with far-right Vox on 53, a right-wing bloc of 187 — past the "
    "176 needed for a majority. Turnout is about 80%, a 40-year record, and Vox is set to enter national "
    "government for the first time.",
    F(SANS, 23), width=CW, leading=1.2)
y += 13

# ---------- dark band: the Gulf ----------
band_h = 128
d.rectangle([M, y, W - M, y + band_h], fill=INK)
d.text((M + 20, y + 12), "THE GULF FLARES", font=F(SANS_B, 25), fill=GOLD)
d.text((M + 20, y + 46), "Saudi-led coalition strikes Ras Isa port and 19 Houthi targets;", font=F(SANS, 22), fill=(245, 242, 235))
d.text((M + 20, y + 72), "Houthis claim a hit on Jeddah port. Pakistan sends troops to", font=F(SANS, 22), fill=(245, 242, 235))
d.text((M + 20, y + 98), "Saudi Arabia under the Mecca defence pact — announced Sunday.", font=F(SANS, 22), fill=(245, 242, 235))
y += band_h + 12

# ---------- story grid: 2 rows x 2 cols ----------
stories = [
    ("UKRAINE", "Drones kill at least six as the war grinds on",
     "Russian strikes kill at least three in Ukraine and wound more than 20; Moscow says it downed "
     "1,017 Ukrainian drones for a second night. In Zaporizhzhia a girl of 14 is pulled alive from "
     "rubble; her mother is killed. Zelenskyy offers a front-line ceasefire but rules out recognising annexations."),
    ("STRAIT OF HORMUZ", "Iran claims tankers hit mines and caught fire",
     "The IRGC says two tankers — one a supertanker carrying 2m+ barrels — struck mines in the strait "
     "on Sunday, and claims a third later in the day. The claims are unverified and no ships are named."),
    ("GAZA", "Two killed in Gaza despite the ceasefire",
     "Israeli drone strikes and gunfire kill two Palestinians on Sunday. The UN chief condemns the "
     "killing of two Doctors Without Borders staff at a Gaza clinic, days after Friday's strike."),
    ("TOMORROW", "Duterte's ICC trial opens on Monday",
     "Former Philippine president Rodrigo Duterte goes on trial at the International Criminal Court in "
     "The Hague over the drug-war killings. Supporters reject the court's jurisdiction."),
]
col_w = (CW - 28) // 2
f_sec, f_head, f_small = F(SANS_B, 18), F(SERIF_B, 29), F(SANS, 19)
grid_top = y
for row in range(2):
    pair = stories[row * 2: row * 2 + 2]
    heights = []
    for sec, head, body in pair:
        hh = 24 + block_height(head, f_head, col_w, 1.1) + 4 + block_height(body, f_small, col_w, 1.16)
        heights.append(hh)
    row_h = max(heights)
    for j, (sec, head, body) in enumerate(pair):
        cx = M + j * (col_w + 28)
        d.text((cx, y), sec, font=f_sec, fill=RED)
        yy = text_block(cx, y + 24, head, f_head, width=col_w, leading=1.1)
        text_block(cx, yy + 4, body, f_small, width=col_w, leading=1.14)
    y += row_h + 8
    if row < 1:
        d.line([M, y - 7, W - M, y - 7], fill=LINE, width=2)
d.line([W // 2, grid_top + 2, W // 2, y - 16], fill=LINE, width=2)

# ---------- footer ----------
rule(y, 2); y += 11
y = text_block(M, y,
    "ALSO TODAY: OPEC+ ministers meet on Sunday and set no 2027 production quotas.",
    F(SANS, 18), width=CW, leading=1.2)
assert y <= H - 8, f"overflow: y={y}"
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, optimize=True)
print("wrote", out, os.path.getsize(out), "bytes; bottom y =", y)
