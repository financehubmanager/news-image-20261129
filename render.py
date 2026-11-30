#!/usr/bin/env python3
"""Render entry.png for make.fun news-image-20261129.

"Sum up 29 November's world news in one image": a newspaper front page
with a masthead naming the day, one lead story and six more stories in a
2x3 grid. Every icon is drawn from scratch with PIL primitives; no photos,
no copied artwork. Facts verified against Reuters / AP / CNN / BBC / USGS
/ FT reports of 29-30 November 2026 (see BUILD_REPORT.md and
REFRESH_REPORT.md). v2 refresh (30 Nov): the lead now carries the Spanish
election RESULT, and five of the seven stories are events of 29 Nov
itself (Spain results, Eisenkot rebuff, Sunday Hormuz claims, Bondi
award, Kamchatka quake); the other two carry a 29 Nov status update.
"""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
NAVY = (15, 42, 74)
GOLD = (201, 162, 39)
INK = (24, 24, 24)
MUTED = (90, 90, 88)
CARD = (255, 255, 255)
FOOT = (110, 110, 108)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
F_BOLD = FONT_DIR + "DejaVuSans-Bold.ttf"
F_REG = FONT_DIR + "DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Wrap text into lines that fit max_w pixels."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit_font(draw, text, path, size, max_w):
    """Largest font size <= size that fits text in max_w."""
    while size > 10:
        f = font(path, size)
        if draw.textlength(text, font=f) <= max_w:
            return f
        size -= 2
    return font(path, 10)


# ---------------------------------------------------------------- icons
def icon_ballot(d, cx, cy, r, c, _c2=None):
    """Ballot box with a checked slip."""
    d.rounded_rectangle([cx - r * 0.55, cy - r * 0.10, cx + r * 0.55, cy + r * 0.60],
                        radius=r * 0.10, fill=c)
    d.rectangle([cx - r * 0.70, cy - r * 0.28, cx + r * 0.70, cy - r * 0.06],
                fill=c)
    d.rectangle([cx - r * 0.22, cy - r * 0.16, cx + r * 0.22, cy - r * 0.10],
                fill=(255, 255, 255))
    # slip sticking out, tilted
    d.polygon([(cx - r * 0.30, cy - r * 0.95), (cx + r * 0.30, cy - r * 0.75),
               (cx + r * 0.18, cy - r * 0.30), (cx - r * 0.42, cy - r * 0.50)],
              fill=(255, 255, 255), outline=c)
    d.line([(cx - r * 0.28, cy - r * 0.62), (cx - r * 0.10, cy - r * 0.42),
            (cx + r * 0.18, cy - r * 0.68)], fill=c, width=max(3, r // 10))


def icon_swap(d, cx, cy, r, c, _c2=None):
    """Two opposing arrows: a swap / rotating premiership."""
    w = max(4, r // 6)
    ay = r * 0.38
    # top arrow, pointing right
    d.line([cx - r * 0.62, cy - ay, cx + r * 0.62, cy - ay], fill=c, width=w)
    d.polygon([(cx + r * 0.62, cy - ay), (cx + r * 0.30, cy - ay - r * 0.22),
               (cx + r * 0.30, cy - ay + r * 0.22)], fill=c)
    # bottom arrow, pointing left
    d.line([cx + r * 0.62, cy + ay, cx - r * 0.62, cy + ay], fill=c, width=w)
    d.polygon([(cx - r * 0.62, cy + ay), (cx - r * 0.30, cy + ay - r * 0.22),
               (cx - r * 0.30, cy + ay + r * 0.22)], fill=c)


def icon_padlock(d, cx, cy, r, c, _c2=None):
    """Padlock: shackle, body, keyhole."""
    w = max(4, r // 7)
    d.arc([cx - r * 0.38, cy - r * 0.75, cx + r * 0.38, cy + r * 0.05],
          start=180, end=360, fill=c, width=w)
    d.rounded_rectangle([cx - r * 0.60, cy - r * 0.10, cx + r * 0.60, cy + r * 0.65],
                        radius=r * 0.10, fill=c)
    d.ellipse([cx - r * 0.12, cy + r * 0.05, cx + r * 0.12, cy + r * 0.29],
              fill=(255, 255, 255))
    d.polygon([(cx - r * 0.07, cy + r * 0.22), (cx + r * 0.07, cy + r * 0.22),
               (cx, cy + r * 0.48)], fill=(255, 255, 255))


def icon_tanker(d, cx, cy, r, c, _c2=None):
    """Oil tanker: hull, tank domes, bridge, smoke."""
    # smoke puffs from the stack
    for dx, dy, rr in ((-0.42, -0.72, 0.16), (-0.52, -0.92, 0.12),
                       (-0.30, -0.95, 0.10)):
        d.ellipse([cx + dx * r - rr * r, cy + dy * r - rr * r,
                   cx + dx * r + rr * r, cy + dy * r + rr * r],
                  fill=(150, 150, 148))
    # hull
    d.polygon([(cx - r * 0.85, cy + r * 0.10), (cx + r * 0.85, cy + r * 0.10),
               (cx + r * 0.65, cy + r * 0.55), (cx - r * 0.65, cy + r * 0.55)],
              fill=c)
    d.rectangle([cx - r * 0.85, cy - r * 0.02, cx + r * 0.85, cy + r * 0.12],
                fill=c)
    # tank domes on deck
    for dx in (-0.45, 0.0, 0.45):
        d.ellipse([cx + dx * r - r * 0.20, cy - r * 0.42,
                   cx + dx * r + r * 0.20, cy - r * 0.02], fill=c)
    # bridge tower at the stern
    d.rectangle([cx - r * 0.88, cy - r * 0.62, cx - r * 0.55, cy - r * 0.02],
                fill=c)
    d.rectangle([cx - r * 0.95, cy - r * 0.72, cx - r * 0.48, cy - r * 0.60],
                fill=c)
    # water line
    d.line([cx - r * 0.95, cy + r * 0.68, cx + r * 0.95, cy + r * 0.68],
           fill=c, width=max(3, r // 10))


def icon_seismo(d, cx, cy, r, c, _c2=None):
    """Seismograph trace over a cracked ground line."""
    w = max(3, r // 9)
    pts = [(cx - r * 0.85, cy),
           (cx - r * 0.55, cy),
           (cx - r * 0.45, cy - r * 0.30),
           (cx - r * 0.32, cy + r * 0.35),
           (cx - r * 0.18, cy - r * 0.70),
           (cx - r * 0.02, cy + r * 0.55),
           (cx + r * 0.12, cy - r * 0.25),
           (cx + r * 0.28, cy + r * 0.15),
           (cx + r * 0.45, cy),
           (cx + r * 0.85, cy)]
    d.line(pts, fill=c, width=w, joint="curve")
    # ground crack below
    d.line([(cx - r * 0.60, cy + r * 0.62), (cx - r * 0.30, cy + r * 0.78),
            (cx - r * 0.05, cy + r * 0.62), (cx + r * 0.30, cy + r * 0.80),
            (cx + r * 0.60, cy + r * 0.64)], fill=c, width=max(2, r // 14))


def icon_ship(d, cx, cy, r, c, _c2=None):
    """Container ship: hull, stacked boxes, bridge."""
    # containers
    for row, yy in enumerate((-0.55, -0.25)):
        for col in range(3):
            x0 = cx - r * 0.75 + col * r * 0.42
            d.rectangle([x0, cy + yy * r, x0 + r * 0.36, cy + (yy + 0.26) * r],
                        fill=c if (row + col) % 2 == 0 else (90, 130, 170))
    # bridge tower
    d.rectangle([cx + r * 0.55, cy - r * 0.70, cx + r * 0.85, cy - r * 0.02],
                fill=c)
    d.rectangle([cx + r * 0.48, cy - r * 0.80, cx + r * 0.92, cy - r * 0.68],
                fill=c)
    # hull
    d.polygon([(cx - r * 0.90, cy + r * 0.05), (cx + r * 0.90, cy + r * 0.05),
               (cx + r * 0.70, cy + r * 0.50), (cx - r * 0.70, cy + r * 0.50)],
              fill=c)
    # water line
    d.line([cx - r * 0.95, cy + r * 0.64, cx + r * 0.95, cy + r * 0.64],
           fill=c, width=max(3, r // 10))


def icon_medal(d, cx, cy, r, c, _c2=None):
    """Bravery medal: ribbon V and a star in a gold disc."""
    # ribbon
    d.polygon([(cx - r * 0.55, cy - r * 0.90), (cx - r * 0.15, cy - r * 0.90),
               (cx - r * 0.05, cy - r * 0.15), (cx - r * 0.45, cy - r * 0.15)],
              fill=(178, 34, 34))
    d.polygon([(cx + r * 0.55, cy - r * 0.90), (cx + r * 0.15, cy - r * 0.90),
               (cx + r * 0.05, cy - r * 0.15), (cx + r * 0.45, cy - r * 0.15)],
              fill=(30, 80, 160))
    # medal disc
    d.ellipse([cx - r * 0.55, cy - r * 0.25, cx + r * 0.55, cy + r * 0.85],
              fill=GOLD, outline=(150, 115, 20), width=max(2, r // 14))
    # five-point star
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + math.pi * i / 5
        rad = r * 0.38 if i % 2 == 0 else r * 0.16
        pts.append((cx + rad * math.cos(ang), cy + r * 0.30 + rad * math.sin(ang)))
    d.polygon(pts, fill=(255, 255, 255))


def icon_volcano(d, cx, cy, r, c, _c2=None):
    """Volcano: smoking cone with a snow-capped peak."""
    # smoke puffs above the crater
    for dx, dy, rr in ((-0.10, -0.88, 0.14), (0.12, -0.98, 0.11),
                       (0.28, -0.82, 0.09)):
        d.ellipse([cx + dx * r - rr * r, cy + dy * r - rr * r,
                   cx + dx * r + rr * r, cy + dy * r + rr * r],
                  fill=(150, 150, 148))
    # cone
    d.polygon([(cx - r * 0.85, cy + r * 0.70), (cx - r * 0.28, cy - r * 0.55),
               (cx + r * 0.28, cy - r * 0.55), (cx + r * 0.85, cy + r * 0.70)],
              fill=c)
    # snow cap
    d.polygon([(cx - r * 0.28, cy - r * 0.55), (cx + r * 0.28, cy - r * 0.55),
               (cx + r * 0.10, cy - r * 0.28), (cx, cy - r * 0.38),
               (cx - r * 0.10, cy - r * 0.28)], fill=(255, 255, 255))
    # ground line
    d.line([cx - r * 0.95, cy + r * 0.70, cx + r * 0.95, cy + r * 0.70],
           fill=c, width=max(3, r // 10))


# ---------------------------------------------------------------- stories
# (tag, headline, summary, accent colour, badge colour, icon fn)
STORIES = [
    # lead story
    ("SPAIN  ·  POLITICS",
     "PP wins Spain; right bloc takes majority",
     "PP 134 seats, PSOE 115, Vox 53; Sánchez concedes.",
     (178, 34, 34), (178, 34, 34), icon_ballot),
    ("ISRAEL  ·  POLITICS",
     "Eisenkot rebuffs Netanyahu unity bid",
     "Unity talks collapse after Sunday meeting.",
     (30, 80, 160), (30, 80, 160), icon_swap),
    ("UK  ·  CYBERATTACK",
     "DWP confirms cyberattack",
     "Still offline Sunday; payments normal.",
     (120, 60, 140), (120, 60, 140), icon_padlock),
    ("HORMUZ  ·  ENERGY",
     "Iran says tankers hit mines",
     "IRGC claims two hit Sunday; US calls it fake.",
     (40, 90, 140), (40, 90, 140), icon_tanker),
    ("USA  ·  DISASTER",
     "M5.0 quake rattles Los Angeles",
     "100+ aftershocks by Sunday; no major damage.",
     (160, 90, 20), (160, 90, 20), icon_seismo),
    ("RUSSIA  ·  DISASTER",
     "M6.7 quake strikes Kamchatka",
     "Deep tremor felt in Petropavlovsk; no damage.",
     (60, 80, 110), (60, 80, 110), icon_volcano),
    ("AUSTRALIA  ·  HONOUR",
     "Bondi hero takes top bravery award",
     "Cross of Valour for disarming Bondi gunman.",
     (140, 30, 60), (140, 30, 60), icon_medal),
]


def draw_lead(d, x, y, w, h, story):
    tag, head, summ, accent, badge, icon = story
    d.rounded_rectangle([x, y, x + w, y + h], radius=10, fill=CARD)
    d.rounded_rectangle([x, y, x + 12, y + h], radius=6, fill=accent)
    cx, cy, r = x + 78, y + h // 2, 52
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(247, 243, 234))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=accent, width=3)
    icon(d, cx, cy, 34, badge)
    tx = x + 152
    tf = font(F_BOLD, 22)
    d.text((tx, y + 16), tag, font=tf, fill=accent)
    hf = fit_font(d, head, F_BOLD, 40, w - 152 - 28)
    lines = wrap(d, head, hf, w - 152 - 28)
    ly = y + 48
    for ln in lines[:2]:
        d.text((tx, ly), ln, font=hf, fill=INK)
        ly += 46
    sf = font(F_REG, 25)
    slines = wrap(d, summ, sf, w - 152 - 28)
    sy = max(ly + 6, y + h - 34 - 25 * (len(slines[:2]) - 1))
    for ln in slines[:2]:
        d.text((tx, sy), ln, font=sf, fill=MUTED)
        sy += 29


def draw_card(d, x, y, w, h, story):
    tag, head, summ, accent, badge, icon = story
    d.rounded_rectangle([x, y, x + w, y + h], radius=10, fill=CARD)
    d.rectangle([x + 10, y, x + w - 10, y + 8], fill=accent)
    cx, cy, r = x + 46, y + 52, 30
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(247, 243, 234))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=accent, width=2)
    icon(d, cx, cy, 20, badge)
    tx = x + 20
    tf = fit_font(d, tag, F_BOLD, 19, w - 40)
    d.text((tx, y + 92), tag, font=tf, fill=accent)
    # headline: shrink until it wraps to at most 2 lines (fail loudly if
    # it never fits, instead of silently dropping words)
    lines, hf = [], font(F_BOLD, 29)
    for size in (29, 27, 25, 23, 21):
        hf = font(F_BOLD, size)
        lines = wrap(d, head, hf, w - 40)
        if len(lines) <= 2:
            break
    assert len(lines) <= 2, (tag, head, lines)
    lh = 35 if hf.size >= 29 else 33
    ly = y + 122
    for ln in lines[:2]:
        d.text((tx, ly), ln, font=hf, fill=INK)
        ly += lh
    # summary: shrink until at most 2 lines, bottom-anchored, never
    # overlapping the headline
    slines, sf = [], font(F_REG, 22)
    for size in (22, 21, 20, 19, 18):
        sf = font(F_REG, size)
        slines = wrap(d, summ, sf, w - 40)
        if len(slines) <= 2:
            break
    assert len(slines) <= 2, (tag, summ, slines)
    slines = slines[:2]
    sh = 26 if sf.size >= 22 else 24
    sy = y + h - 12 - sh * len(slines)
    assert sy >= ly + 4, (tag, lines, slines)
    for ln in slines:
        d.text((tx, sy), ln, font=sf, fill=MUTED)
        sy += sh
    print(tag, "| head:", lines, "| summ:", slines)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead
    d.rectangle([0, 0, W, 132], fill=NAVY)
    d.text((28, 14), "THE WORLD IN ONE DAY", font=font(F_BOLD, 26), fill=GOLD)
    date = "SUNDAY, 29 NOVEMBER 2026"
    df = fit_font(d, date, F_BOLD, 56, W - 56)
    d.text((28, 48), date, font=df, fill=(255, 255, 255))
    d.rectangle([0, 132, W, 138], fill=GOLD)

    # lead story
    draw_lead(d, 28, 152, 968, 158, STORIES[0])

    # 2 x 3 grid
    gx, gy = 28, 326
    cw, chh, gap = 312, 276, 16
    for i, story in enumerate(STORIES[1:]):
        col, row = i % 3, i // 3
        draw_card(d, gx + col * (cw + gap), gy + row * (chh + gap),
                  cw, chh, story)

    # footer
    d.line([28, 916, 996, 916], fill=(200, 192, 175), width=2)
    ff = font(F_REG, 20)
    foot = "Sources: Reuters · AP · CNN · BBC · USGS · FT — 29 November 2026"
    fw = d.textlength(foot, font=ff)
    d.text(((W - fw) / 2, 932), foot, font=ff, fill=FOOT)

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
