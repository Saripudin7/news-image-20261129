#!/usr/bin/env python3
"""Render the news-image-20261129 entry: a 1024x1024 newspaper-style
infographic summing up the world's news of Sunday 29 November 2026.

Run:  python3 render.py [output-path]
Default output is entry.png next to this script.
Only Pillow is needed at build time; main.py (the graded program) is
stdlib-only and merely copies the rendered entry.png.
"""

import os
import sys
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 30

PAPER = (247, 243, 234)      # warm newsprint
INK = (18, 30, 48)           # near-black navy
NAVY = (16, 42, 74)
RED = (178, 34, 34)
GOLD = (184, 134, 11)
CARD = (255, 255, 255)
MUTED = (90, 98, 110)
RULE = (200, 192, 174)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_TITLE = font("DejaVuSans-Bold.ttf", 56)
F_KICKER = font("DejaVuSans-Bold.ttf", 21)
F_SUB = font("DejaVuSans.ttf", 21)
F_TAG = font("DejaVuSans-Bold.ttf", 17)
F_HEAD = font("DejaVuSans-Bold.ttf", 25)
F_BODY = font("DejaVuSans.ttf", 20)
F_TICK = font("DejaVuSans-Bold.ttf", 18)
F_TICK_BODY = font("DejaVuSans.ttf", 18)
F_FOOT = font("DejaVuSans.ttf", 16)


def wrap(draw, text, fnt, width):
    """Greedy word wrap measured with the real font."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_globe(draw, cx, cy, r, colour):
    """Simple line globe: circle + meridians + parallels."""
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=colour, width=4)
    draw.ellipse([cx - r * 0.45, cy - r, cx + r * 0.45, cy + r],
                 outline=colour, width=3)
    draw.line([cx - r, cy, cx + r, cy], fill=colour, width=3)
    draw.arc([cx - r, cy - r * 0.55, cx + r, cy + r * 0.55],
             start=200, end=340, fill=colour, width=3)
    draw.arc([cx - r, cy - r * 0.55, cx + r, cy + r * 0.55],
             start=20, end=160, fill=colour, width=3)


def icon_ballot(draw, cx, cy, r, colour):
    # Ballot box with a check mark.
    s = r * 1.15
    draw.rectangle([cx - s, cy - s * 0.25, cx + s, cy + s], fill=colour)
    draw.rectangle([cx - s * 0.55, cy - s * 0.75, cx + s * 0.55, cy - s * 0.25],
                   outline=colour, width=4)
    draw.line([cx - s * 0.35, cy + s * 0.25, cx - s * 0.05, cy + s * 0.6,
               cx + s * 0.5, cy - s * 0.35], fill=(255, 255, 255), width=6)


def icon_tanker(draw, cx, cy, r, colour):
    # Oil tanker hull, bridge and waves.
    s = r
    draw.polygon([(cx - s, cy + s * 0.1), (cx + s, cy + s * 0.1),
                  (cx + s * 0.8, cy + s * 0.55), (cx - s * 0.8, cy + s * 0.55)],
                 fill=colour)
    draw.rectangle([cx + s * 0.35, cy - s * 0.55, cx + s * 0.7, cy + s * 0.1],
                   fill=colour)
    draw.rectangle([cx - s * 0.5, cy - s * 0.35, cx - s * 0.15, cy + s * 0.1],
                   fill=colour)
    for i, wx in enumerate((-0.9, -0.3, 0.3, 0.9)):
        draw.arc([cx + wx * s - s * 0.28, cy + s * 0.62,
                  cx + wx * s + s * 0.28, cy + s * 0.98],
                 start=0, end=180, fill=colour, width=4)


def icon_drone(draw, cx, cy, r, colour):
    # Quadcopter: four rotors, arms, body.
    s = r
    for dx, dy in ((-0.62, -0.55), (0.62, -0.55), (-0.62, 0.55), (0.62, 0.55)):
        px, py = cx + dx * s, cy + dy * s
        draw.line([cx, cy, px, py], fill=colour, width=5)
        draw.ellipse([px - s * 0.28, py - s * 0.12, px + s * 0.28, py + s * 0.12],
                     fill=colour)
    draw.ellipse([cx - s * 0.34, cy - s * 0.3, cx + s * 0.34, cy + s * 0.3],
                 fill=colour)
    draw.ellipse([cx - s * 0.14, cy - s * 0.12, cx + s * 0.14, cy + s * 0.12],
                 fill=(255, 255, 255))


def icon_burst(draw, cx, cy, r, colour):
    # Explosion burst: spiked star.
    import math
    pts = []
    for i in range(16):
        ang = math.pi * i / 8
        rad = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
    draw.polygon(pts, fill=colour)
    draw.ellipse([cx - r * 0.22, cy - r * 0.22, cx + r * 0.22, cy + r * 0.22],
                 fill=(255, 255, 255))


def icon_virus(draw, cx, cy, r, colour):
    # Microbe: spiked circle.
    import math
    for i in range(10):
        ang = 2 * math.pi * i / 10
        x1 = cx + r * 0.62 * math.cos(ang)
        y1 = cy + r * 0.62 * math.sin(ang)
        x2 = cx + r * 0.95 * math.cos(ang)
        y2 = cy + r * 0.95 * math.sin(ang)
        draw.line([x1, y1, x2, y2], fill=colour, width=5)
        draw.ellipse([x2 - 4, y2 - 4, x2 + 4, y2 + 4], fill=colour)
    draw.ellipse([cx - r * 0.62, cy - r * 0.62, cx + r * 0.62, cy + r * 0.62],
                 fill=colour)
    draw.ellipse([cx - r * 0.3, cy - r * 0.32, cx - r * 0.05, cy - r * 0.07],
                 fill=(255, 255, 255))
    draw.ellipse([cx + r * 0.08, cy + r * 0.1, cx + r * 0.28, cy + r * 0.3],
                 fill=(255, 255, 255))


def icon_rocket(draw, cx, cy, r, colour):
    # Rocket pointing up: nose cone, body, window, fins, flame.
    s = r
    draw.polygon([(cx, cy - s), (cx + s * 0.42, cy - s * 0.25),
                  (cx + s * 0.42, cy + s * 0.35), (cx - s * 0.42, cy + s * 0.35),
                  (cx - s * 0.42, cy - s * 0.25)], fill=colour)
    draw.ellipse([cx - s * 0.18, cy - s * 0.5, cx + s * 0.18, cy - s * 0.14],
                 fill=(255, 255, 255))
    draw.polygon([(cx - s * 0.42, cy + s * 0.15), (cx - s * 0.42, cy + s * 0.35),
                  (cx - s * 0.75, cy + s * 0.7)], fill=colour)
    draw.polygon([(cx + s * 0.42, cy + s * 0.15), (cx + s * 0.42, cy + s * 0.35),
                  (cx + s * 0.75, cy + s * 0.7)], fill=colour)
    draw.polygon([(cx - s * 0.16, cy + s * 0.35), (cx + s * 0.16, cy + s * 0.35),
                  (cx, cy + s * 0.85)], fill=(255, 214, 90))


ICONS = {
    "ballot": icon_ballot,
    "tanker": icon_tanker,
    "drone": icon_drone,
    "burst": icon_burst,
    "virus": icon_virus,
    "rocket": icon_rocket,
}

# (tag, accent colour, icon, headline, body, source)
STORIES = [
    ("SPAIN  ·  POLITICS", RED, "ballot",
     "Spain swings right",
     "The People's Party and far-right Vox win a parliamentary "
     "majority; PM Pedro Sánchez concedes defeat after eight years "
     "in office.",
     "Reuters"),
    ("STRAIT OF HORMUZ  ·  CONFLICT", NAVY, "tanker",
     "Tankers hit by mines",
     "Two oil tankers strike naval mines in the Strait of Hormuz; "
     "US forces say they destroyed an Iranian drone laying mines.",
     "US CENTCOM · Iran"),
    ("UKRAINE  ·  WAR", RED, "drone",
     "1,246 drones downed",
     "Russia says it shot down 1,246 Ukrainian drones overnight; "
     "strikes across Ukraine kill at least 10 people.",
     "Reuters"),
    ("MYANMAR  ·  CONFLICT", NAVY, "burst",
     "Airstrikes kill 50+",
     "Military airstrikes kill more than 50 people over the "
     "weekend, including guests at a wedding in Mobye.",
     "Wire reports"),
    ("DR CONGO  ·  HEALTH", (34, 120, 86), "virus",
     "Ebola deaths pass 6,000",
     "The death toll in Congo's Ebola outbreak passes 6,000, "
     "government data shows, as the health crisis deepens.",
     "Reuters"),
    ("SPACE  ·  CHINA", GOLD, "rocket",
     "Shenzhou-23 heads home",
     "China's Shenzhou-23 undocks from Tiangong with the first "
     "Pakistani astronaut aboard, beginning its return to Earth.",
     "Xinhua"),
]

TICKER = ("Pakistan sends troops to Saudi Arabia  •  "
          "France wins first Nations Championship 40–34  •  "
          "Measles deaths at historic low, WHO says  •  "
          "Albania protests turn violent, day 2  •  "
          "5.0 quake hits Los Angeles")


def render(path):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead -------------------------------------------------------
    d.line([MARGIN, 26, W - MARGIN, 26], fill=INK, width=3)
    draw_globe(d, MARGIN + 34, 78, 30, NAVY)
    d.text((MARGIN + 76, 44), "THE WORLD IN ONE DAY", font=F_KICKER, fill=RED)
    d.text((MARGIN + 76, 72), "Six stories that defined the day",
           font=F_SUB, fill=MUTED)
    d.text((MARGIN, 116), "SUNDAY 29 NOVEMBER 2026", font=F_TITLE, fill=INK)
    d.line([MARGIN, 186, W - MARGIN, 186], fill=INK, width=3)
    d.line([MARGIN, 192, W - MARGIN, 192], fill=RULE, width=1)

    # ---- Story cards: 2 columns x 3 rows --------------------------------
    gap = 14
    card_w = (W - 2 * MARGIN - gap) // 2
    card_h = 212
    top = 206
    for i, (tag, accent, icon, head, body, src) in enumerate(STORIES):
        col, row = i % 2, i // 2
        x0 = MARGIN + col * (card_w + gap)
        y0 = top + row * (card_h + gap)
        x1, y1 = x0 + card_w, y0 + card_h
        d.rounded_rectangle([x0, y0, x1, y1], radius=10, fill=CARD,
                            outline=RULE, width=1)
        d.rectangle([x0, y0 + 10, x0 + 7, y1 - 10], fill=accent)
        # Icon badge, top right.
        bx, by = x1 - 52, y0 + 46
        d.ellipse([bx - 34, by - 34, bx + 34, by + 34], fill=accent)
        ICONS[icon](d, bx, by, 22, (255, 255, 255))
        # Tag + headline + body.
        tx = x0 + 22
        d.text((tx, y0 + 16), tag, font=F_TAG, fill=accent)
        head_lines = wrap(d, head, F_HEAD, card_w - 22 - 84)
        hy = y0 + 42
        for line in head_lines[:2]:
            d.text((tx, hy), line, font=F_HEAD, fill=INK)
            hy += 32
        by_y = hy + 6
        for line in wrap(d, body, F_BODY, card_w - 44)[:3]:
            d.text((tx, by_y), line, font=F_BODY, fill=(52, 60, 72))
            by_y += 26
        d.text((tx, y1 - 28), "Source: " + src, font=F_FOOT, fill=MUTED)

    # ---- Also-today ticker ----------------------------------------------
    ty0 = top + 3 * card_h + 2 * gap + 12
    ty1 = ty0 + 96
    d.rounded_rectangle([MARGIN, ty0, W - MARGIN, ty1], radius=10, fill=NAVY)
    d.text((MARGIN + 20, ty0 + 12), "ALSO TODAY", font=F_TICK, fill=(255, 214, 90))
    tick_lines = wrap(d, TICKER, F_TICK_BODY, W - 2 * MARGIN - 40)
    ly = ty0 + 38
    for line in tick_lines[:2]:
        d.text((MARGIN + 20, ly), line, font=F_TICK_BODY,
               fill=(235, 238, 242))
        ly += 24

    # ---- Footer ----------------------------------------------------------
    fy = ty1 + 14
    d.line([MARGIN, fy, W - MARGIN, fy], fill=RULE, width=1)
    d.text((MARGIN, fy + 8),
           "Sources: Reuters · AP · Xinhua · WHO · US CENTCOM — "
           "events of 29 November 2026",
           font=F_FOOT, fill=MUTED)

    img.save(path, format="PNG", optimize=True)
    return path


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "entry.png")
    render(out)
    print("wrote", out, os.path.getsize(out), "bytes")
