#!/usr/bin/env python3
"""Draw the world news of Friday 27 November 2026 as one 1024x1024 PNG.

Everything is drawn with PIL shapes and DejaVu text: no generated images,
no stock or copyrighted art, no logos. Output is deterministic: running this
script twice produces byte-identical PNG files.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

PAPER = (247, 243, 234)
INK = (28, 26, 23)
CARD = (255, 253, 248)
BORDER = (217, 210, 194)
MUTED = (110, 104, 92)
RED = (179, 32, 44)
RED_DARK = (141, 22, 34)
RED_TINT = (253, 236, 234)
WHITE = (255, 255, 255)
CREAM = (216, 210, 196)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
BOLD = FONT_DIR + "DejaVuSans-Bold.ttf"
REG = FONT_DIR + "DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


REGIONS = {
    "Americas": (37, 99, 235),
    "Europe": (124, 58, 237),
    "Middle East": (217, 119, 6),
    "Africa": (5, 150, 105),
    "Asia": (219, 39, 119),
    "Oceania": (8, 145, 178),
    "Culture": (100, 116, 139),
    "World": (120, 113, 108),
}

# ---------------------------------------------------------------- stories

LEAD = {
    "region": "Americas",
    "tag": "AMERICAS  ·  ECONOMY",
    "headline": "WORLD HITS BACK AT US TARIFFS",
    "fact": "Japan, Singapore, Brazil protest new levies",
    "pic": "bars",
}

TIER2 = [
    {"region": "Middle East", "headline": "HOUTHIS HIT JAZAN REFINERY",
     "fact": "1 worker killed; 50 targets hit", "pic": "flame"},
    {"region": "Middle East", "headline": "TRUMP: VICTORY AT HAND IN IRAN",
     "fact": "Offers Tehran a deal", "pic": "rocket"},
    {"region": "Asia", "headline": "NVIDIA HALTS CHIP SHIPMENTS",
     "fact": "4 SE Asian nations hit", "pic": "globe"},
    {"region": "Oceania", "headline": "NZ COALITION LOSES MAJORITY",
     "fact": "65 of 130 seats; talks loom", "pic": "scales"},
]

# headline <= ~30 chars so it wraps to at most 3 lines in a small tile
TIER3 = [
    {"region": "Middle East", "headline": "IRAN DENIES KUWAIT DRONE HIT",
     "fact": "2 Italians killed", "pic": "target"},
    {"region": "Middle East", "headline": "ERDOGAN SIGNS DEFENCE PACT",
     "fact": "Trilateral pact", "pic": "flag"},
    {"region": "Middle East", "headline": "ISRAELI STRIKES HIT GAZA",
     "fact": "5 homes destroyed", "pic": "target"},
    {"region": "Middle East", "headline": "IRAQ SHUTS 2 BORDER CROSSINGS",
     "fact": "Kurdistan, Syria, Iran", "pic": "flag"},
    {"region": "Europe", "headline": "DRONES HIT ST PETERSBURG",
     "fact": "Air traffic disrupted", "pic": "jet"},
    {"region": "Europe", "headline": "DRONE ENTERS LATVIA AIRSPACE",
     "fact": "Armed forces confirm", "pic": "drone"},
    {"region": "Europe", "headline": "UK CONDEMNS KUWAIT DRONE HIT",
     "fact": "2 Italians killed", "pic": "gavel"},
    {"region": "Asia", "headline": "CHINA INDUSTRIAL PROFITS +20%",
     "fact": "October, 5-month high", "pic": "bars"},
    {"region": "Asia", "headline": "CHINA DRILLS TAIWAN LANDING",
     "fact": "Floating bridge, 800 m", "pic": "ship"},
    {"region": "Asia", "headline": "BEIJING SLAMS TOKYO",
     "fact": "Weapons dispute", "pic": "gavel"},
    {"region": "Asia", "headline": "HONG KONG MARKS FIRE ANNIVERSARY",
     "fact": "168 killed, 1 yr on", "pic": "flame"},
    {"region": "Asia", "headline": "INDIA CONGRESS MARCHES",
     "fact": "Vote-theft protests", "pic": "people"},
    {"region": "Asia", "headline": "INDIA MEGA-WEDDING DRAWS 400,000",
     "fact": "Helipads, 500 chefs", "pic": "crown"},
    {"region": "Asia", "headline": "BANGKOK REFINERY BLAST",
     "fact": "9 injured", "pic": "flame"},
    {"region": "Asia", "headline": "DELHI AIR STAYS 'POOR'",
     "fact": "AQI 228", "pic": "smoke"},
    {"region": "Asia", "headline": "HETERO SHIPS HIV DRUG TO AFRICA",
     "fact": "Prevention drug", "pic": "ship"},
    {"region": "Asia", "headline": "BANGLADESH WORKERS CLASH",
     "fact": "Over low wages", "pic": "people"},
    {"region": "Asia", "headline": "CHINA UNVEILS FARM AI MODEL",
     "fact": "Tianji, agriculture first", "pic": "wheat"},
    {"region": "Asia", "headline": "PAKISTAN TO HOST DEFENCE TALKS",
     "fact": "Saudi, Turkey pact", "pic": "flag"},
    {"region": "Americas", "headline": "US ARMY LAUNCHES HYPERSONICS",
     "fact": "Dark Eagle first", "pic": "rocket"},
    {"region": "Americas", "headline": "NY THANKSGIVING STORM CHAOS",
     "fact": "Emergency declared", "pic": "storm"},
    {"region": "Americas", "headline": "ARGENTINA BANS MONEY PRINTING",
     "fact": "Central bank curbed", "pic": "percent"},
    {"region": "Africa", "headline": "EBOLA IN CONGO HITS 12,000",
     "fact": "Responders evacuate", "pic": "globe"},
    {"region": "Africa", "headline": "SUDAN REJECTS TALKS",
     "fact": "Dialogue plan refused", "pic": "scales"},
    {"region": "Europe", "headline": "LILLE STUN BAYERN 2–1",
     "fact": "League shock", "pic": "ball"},
    {"region": "Europe", "headline": "REAL MADRID HIT PSV 5–1",
     "fact": "Bellingham goal", "pic": "ball"},
    {"region": "Europe", "headline": "GORDON IS PLAYER OF THE WEEK",
     "fact": "Beats Mbappé", "pic": "crown"},
    {"region": "Oceania", "headline": "AUSTRALIA PASSES SAFETY LAW",
     "fact": "Big Tech fined", "pic": "gavel"},
    {"region": "Oceania", "headline": "NZ DOLLAR AT 17-YEAR LOW",
     "fact": "Up after count", "pic": "chart_down"},
    {"region": "Culture", "headline": "TAIWAN AI IMAGE ROW",
     "fact": "Election deepfake", "pic": "film"},
    {"region": "Culture", "headline": "SAMAY RAINA: 1M YOUTUBE MEMBERS",
     "fact": "First ever", "pic": "film"},
    {"region": "World", "headline": "SHIPPING TO FLATLINE IN 2026",
     "fact": "UN agency warns", "pic": "ship"},
]

# ---------------------------------------------------------------- helpers


def wrap(d, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text(d, xy, s, fnt, fill=INK, anchor="la"):
    d.text(xy, s, font=fnt, fill=fill, anchor=anchor)


# ---------------------------------------------------------------- pictograms
# Each takes (draw, cx, cy, s, color): s is the rough bounding-box size.

def pic_bars(d, cx, cy, s, c):
    w = s / 4.2
    base = cy + s / 2
    heights = [s * 0.35, s * 0.6, s * 0.9]
    for i, hgt in enumerate(heights):
        x0 = cx - s / 2 + i * (w + s * 0.09)
        d.rectangle([x0, base - hgt, x0 + w, base], fill=c)
    d.line([(cx - s / 2, base - s * 0.55), (cx + s / 2 - 4, base - s * 1.05)],
           fill=c, width=max(3, int(s / 12)))
    d.polygon([(cx + s / 2 - 2, base - s * 1.18), (cx + s / 2 + s * 0.1,
                base - s * 0.95), (cx + s / 2 - s * 0.12,
                base - s * 0.92)], fill=c)


def pic_flame(d, cx, cy, s, c):
    h = s
    d.polygon([(cx, cy - h / 2), (cx + h * 0.32, cy - h * 0.05),
               (cx + h * 0.28, cy + h * 0.28), (cx + h * 0.12, cy + h * 0.5),
               (cx - h * 0.12, cy + h * 0.5), (cx - h * 0.28, cy + h * 0.28),
               (cx - h * 0.32, cy - h * 0.05)], fill=c)
    d.ellipse([cx - h * 0.13, cy + h * 0.05, cx + h * 0.13, cy + h * 0.38],
              fill=WHITE)


def pic_rocket(d, cx, cy, s, c):
    w = s * 0.34
    d.polygon([(cx, cy - s / 2), (cx + w / 2, cy - s * 0.1),
               (cx + w / 2, cy + s * 0.25), (cx - w / 2, cy + s * 0.25),
               (cx - w / 2, cy - s * 0.1)], fill=c)
    d.polygon([(cx - w / 2, cy + s * 0.15), (cx - w * 0.95, cy + s * 0.42),
               (cx - w / 2, cy + s * 0.32)], fill=c)
    d.polygon([(cx + w / 2, cy + s * 0.15), (cx + w * 0.95, cy + s * 0.42),
               (cx + w / 2, cy + s * 0.32)], fill=c)
    d.ellipse([cx - w * 0.28, cy - s * 0.12, cx + w * 0.28, cy + s * 0.12],
              fill=WHITE)
    d.polygon([(cx - w * 0.3, cy + s * 0.28), (cx + w * 0.3, cy + s * 0.28),
               (cx, cy + s * 0.52)], fill=(217, 119, 6))


def pic_chart_down(d, cx, cy, s, c):
    d.line([(cx - s / 2, cy + s / 2), (cx + s / 2, cy + s / 2)], fill=c,
           width=max(2, int(s / 14)))
    d.line([(cx - s / 2, cy + s / 2), (cx - s / 2, cy - s / 2)], fill=c,
           width=max(2, int(s / 14)))
    pts = [(cx - s * 0.42, cy - s * 0.3), (cx - s * 0.14, cy - s * 0.05),
           (cx + s * 0.08, cy - s * 0.22), (cx + s * 0.42, cy + s * 0.28)]
    d.line(pts, fill=c, width=max(3, int(s / 10)), joint="curve")
    d.polygon([(cx + s * 0.42, cy + s * 0.28), (cx + s * 0.42, cy + s * 0.05),
               (cx + s * 0.2, cy + s * 0.28)], fill=c)


def pic_jet(d, cx, cy, s, c):
    # top-view plane: long nose-right fuselage, swept wings, tail
    d.polygon([(cx - s * 0.5, cy), (cx + s * 0.28, cy - s * 0.07),
               (cx + s * 0.5, cy), (cx + s * 0.28, cy + s * 0.07)],
              fill=c)
    d.polygon([(cx - s * 0.08, cy - s * 0.02), (cx + s * 0.12, cy - s * 0.44),
               (cx + s * 0.26, cy - s * 0.42), (cx + s * 0.14, cy - s * 0.02)],
              fill=c)
    d.polygon([(cx - s * 0.08, cy + s * 0.02), (cx + s * 0.12, cy + s * 0.44),
               (cx + s * 0.26, cy + s * 0.42), (cx + s * 0.14, cy + s * 0.02)],
              fill=c)
    d.polygon([(cx - s * 0.5, cy - s * 0.02), (cx - s * 0.38, cy - s * 0.3),
               (cx - s * 0.28, cy - s * 0.28), (cx - s * 0.34, cy - s * 0.02)],
              fill=c)
    d.polygon([(cx - s * 0.5, cy + s * 0.02), (cx - s * 0.38, cy + s * 0.3),
               (cx - s * 0.28, cy + s * 0.28), (cx - s * 0.34, cy + s * 0.02)],
              fill=c)


def pic_ship(d, cx, cy, s, c):
    d.polygon([(cx - s * 0.48, cy), (cx + s * 0.48, cy),
               (cx + s * 0.34, cy + s * 0.3), (cx - s * 0.34, cy + s * 0.3)],
              fill=c)
    d.rectangle([cx - s * 0.3, cy - s * 0.32, cx + s * 0.3, cy - s * 0.02],
                fill=c)
    d.line([(cx - s * 0.5, cy + s * 0.44), (cx + s * 0.5, cy + s * 0.44)],
           fill=c, width=max(2, int(s / 12)))


def pic_satellite(d, cx, cy, s, c):
    d.rectangle([cx - s * 0.14, cy - s * 0.14, cx + s * 0.14, cy + s * 0.14],
                fill=c)
    d.rectangle([cx - s * 0.5, cy - s * 0.08, cx - s * 0.2, cy + s * 0.08],
                outline=c, width=max(2, int(s / 14)))
    d.rectangle([cx + s * 0.2, cy - s * 0.08, cx + s * 0.5, cy + s * 0.08],
                outline=c, width=max(2, int(s / 14)))
    d.line([(cx, cy - s * 0.14), (cx + s * 0.2, cy - s * 0.38)], fill=c,
           width=max(2, int(s / 14)))
    d.ellipse([cx + s * 0.12, cy - s * 0.48, cx + s * 0.3, cy - s * 0.3],
              outline=c, width=max(2, int(s / 14)))


def pic_gavel(d, cx, cy, s, c):
    d.line([(cx - s * 0.3, cy + s * 0.4), (cx + s * 0.3, cy - s * 0.2)],
           fill=c, width=max(3, int(s / 10)))
    d.rectangle([cx - s * 0.42, cy - s * 0.42, cx + s * 0.05, cy - s * 0.12],
                fill=c)
    d.line([(cx - s * 0.5, cy + s * 0.48), (cx + s * 0.5, cy + s * 0.48)],
           fill=c, width=max(2, int(s / 12)))


def pic_flag(d, cx, cy, s, c):
    d.line([(cx - s * 0.2, cy - s / 2), (cx - s * 0.2, cy + s / 2)], fill=c,
           width=max(2, int(s / 12)))
    d.polygon([(cx - s * 0.2, cy - s / 2), (cx + s * 0.5, cy - s * 0.28),
               (cx - s * 0.2, cy - s * 0.02)], fill=c)


def pic_people(d, cx, cy, s, c):
    for dx, dy, r in [(-s * 0.2, -s * 0.2, s * 0.14), (s * 0.18, -s * 0.22,
                      s * 0.12), (0, s * 0.05, s * 0.15)]:
        d.ellipse([cx + dx - r, cy + dy - r, cx + dx + r, cy + dy + r],
                  fill=c)
    d.arc([cx - s * 0.42, cy + s * 0.05, cx + s * 0.42, cy + s * 0.55],
          start=180, end=360, fill=c, width=max(3, int(s / 10)))


def pic_storm(d, cx, cy, s, c):
    d.ellipse([cx - s * 0.45, cy - s * 0.2, cx - s * 0.05, cy + s * 0.15],
              fill=c)
    d.ellipse([cx - s * 0.2, cy - s * 0.38, cx + s * 0.25, cy + s * 0.1],
              fill=c)
    d.ellipse([cx + s * 0.05, cy - s * 0.18, cx + s * 0.45, cy + s * 0.15],
              fill=c)
    d.polygon([(cx + s * 0.05, cy + s * 0.1), (cx - s * 0.08, cy + s * 0.32),
               (cx + s * 0.08, cy + s * 0.32), (cx - s * 0.02, cy + s * 0.52)],
              fill=(217, 119, 6))


def pic_boat(d, cx, cy, s, c):
    d.polygon([(cx - s * 0.45, cy + s * 0.1), (cx + s * 0.45, cy + s * 0.1),
               (cx + s * 0.3, cy + s * 0.35), (cx - s * 0.3, cy + s * 0.35)],
              fill=c)
    d.line([(cx, cy + s * 0.1), (cx, cy - s * 0.42)], fill=c,
           width=max(2, int(s / 12)))
    d.polygon([(cx, cy - s * 0.42), (cx + s * 0.38, cy - s * 0.02),
               (cx, cy - s * 0.02)], fill=c)


def pic_globe(d, cx, cy, s, c):
    r = s * 0.42
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=c,
              width=max(2, int(s / 12)))
    d.ellipse([cx - r * 0.45, cy - r, cx + r * 0.45, cy + r], outline=c,
              width=max(2, int(s / 16)))
    d.line([(cx - r, cy), (cx + r, cy)], fill=c, width=max(2, int(s / 16)))


def pic_train(d, cx, cy, s, c):
    d.rectangle([cx - s * 0.3, cy - s * 0.32, cx + s * 0.3, cy + s * 0.22],
                fill=c)
    d.rectangle([cx - s * 0.18, cy - s * 0.18, cx + s * 0.18, cy + s * 0.02],
                fill=WHITE)
    for wx in (-s * 0.18, s * 0.18):
        d.ellipse([cx + wx - s * 0.07, cy + s * 0.22, cx + wx + s * 0.07,
                   cy + s * 0.36], fill=c)
    d.line([(cx - s * 0.5, cy + s * 0.44), (cx + s * 0.5, cy + s * 0.44)],
           fill=c, width=max(2, int(s / 14)))


def pic_percent(d, cx, cy, s, c):
    fnt = font(BOLD, int(s * 0.95))
    d.text((cx, cy), "%", font=fnt, fill=c, anchor="mm")


def pic_pick(d, cx, cy, s, c):
    d.polygon([(cx - s * 0.45, cy + s * 0.4), (cx - s * 0.1, cy - s * 0.3),
               (cx + s * 0.25, cy + s * 0.4)], fill=c)
    d.polygon([(cx + s * 0.1, cy + s * 0.4), (cx + s * 0.32, cy - s * 0.05),
               (cx + s * 0.5, cy + s * 0.4)], fill=c)
    d.line([(cx - s * 0.3, cy - s * 0.42), (cx + s * 0.35, cy + s * 0.1)],
           fill=c, width=max(3, int(s / 10)))


def pic_target(d, cx, cy, s, c):
    for r in (s * 0.45, s * 0.28, s * 0.11):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=c,
                  width=max(2, int(s / 12)))
    d.ellipse([cx - s * 0.06, cy - s * 0.06, cx + s * 0.06, cy + s * 0.06],
              fill=c)


def pic_quake(d, cx, cy, s, c):
    pts = [(cx - s * 0.42, cy - s * 0.35), (cx - s * 0.15, cy - s * 0.05),
           (cx - s * 0.3, cy + s * 0.15), (cx, cy + s * 0.35),
           (cx + s * 0.2, cy + s * 0.05), (cx + s * 0.42, cy - s * 0.25)]
    d.line(pts, fill=c, width=max(3, int(s / 10)), joint="curve")
    d.line([(cx - s * 0.35, cy + s * 0.4), (cx + s * 0.35, cy + s * 0.4)],
           fill=c, width=max(2, int(s / 14)))


def pic_guitar(d, cx, cy, s, c):
    d.ellipse([cx - s * 0.3, cy - s * 0.05, cx + s * 0.12, cy + s * 0.45],
              fill=c)
    d.ellipse([cx - s * 0.08, cy + s * 0.12, cx + s * 0.06, cy + s * 0.26],
              fill=WHITE)
    d.rectangle([cx - s * 0.06, cy - s * 0.45, cx + s * 0.06, cy - s * 0.02],
                fill=c)
    d.rectangle([cx - s * 0.1, cy - s * 0.52, cx + s * 0.1, cy - s * 0.42],
                fill=c)


def pic_film(d, cx, cy, s, c):
    d.rectangle([cx - s * 0.42, cy - s * 0.25, cx + s * 0.42, cy + s * 0.35],
                outline=c, width=max(2, int(s / 12)))
    d.line([(cx - s * 0.42, cy - s * 0.25), (cx + s * 0.42, cy - s * 0.25)],
           fill=c, width=max(3, int(s / 10)))
    for x in (-s * 0.3, -s * 0.1, s * 0.1, s * 0.3):
        d.line([(cx + x, cy - s * 0.25), (cx + x + s * 0.12, cy - s * 0.42)],
               fill=c, width=max(2, int(s / 14)))
    d.polygon([(cx - s * 0.12, cy - s * 0.08), (cx - s * 0.12, cy + s * 0.22),
               (cx + s * 0.2, cy + s * 0.07)], fill=c)


def pic_smoke(d, cx, cy, s, c):
    d.ellipse([cx - s * 0.45, cy - s * 0.15, cx - s * 0.05, cy + s * 0.2],
              fill=c)
    d.ellipse([cx - s * 0.15, cy - s * 0.3, cx + s * 0.3, cy + s * 0.12],
              fill=c)
    d.ellipse([cx + s * 0.1, cy - s * 0.12, cx + s * 0.45, cy + s * 0.2],
              fill=c)
    d.line([(cx - s * 0.4, cy + s * 0.38), (cx + s * 0.4, cy + s * 0.38)],
           fill=c, width=max(2, int(s / 12)))


def pic_scales(d, cx, cy, s, c):
    d.line([(cx, cy - s * 0.4), (cx, cy + s * 0.4)], fill=c,
           width=max(2, int(s / 12)))
    d.line([(cx - s * 0.42, cy - s * 0.28), (cx + s * 0.42, cy - s * 0.28)],
           fill=c, width=max(2, int(s / 12)))
    for dx in (-s * 0.42, s * 0.42):
        d.line([(cx + dx, cy - s * 0.28), (cx + dx, cy + s * 0.05)], fill=c,
               width=max(2, int(s / 16)))
        d.arc([cx + dx - s * 0.16, cy - s * 0.05, cx + dx + s * 0.16,
               cy + s * 0.28], start=0, end=180, fill=c,
              width=max(2, int(s / 12)))
    d.line([(cx - s * 0.3, cy + s * 0.42), (cx + s * 0.3, cy + s * 0.42)],
           fill=c, width=max(2, int(s / 12)))


def pic_wheat(d, cx, cy, s, c):
    d.line([(cx, cy - s * 0.42), (cx, cy + s * 0.5)], fill=c,
           width=max(2, int(s / 12)))
    for dy in (-s * 0.32, -s * 0.12, s * 0.08):
        d.ellipse([cx - s * 0.2, cy + dy - s * 0.07, cx - s * 0.02,
                   cy + dy + s * 0.07], fill=c)
        d.ellipse([cx + s * 0.02, cy + dy - s * 0.07, cx + s * 0.2,
                   cy + dy + s * 0.07], fill=c)
    d.ellipse([cx - s * 0.08, cy - s * 0.5, cx + s * 0.08, cy - s * 0.34],
              fill=c)


def pic_crown(d, cx, cy, s, c):
    d.polygon([(cx - s * 0.45, cy + s * 0.3), (cx - s * 0.45, cy - s * 0.15),
               (cx - s * 0.2, cy + s * 0.05), (cx, cy - s * 0.35),
               (cx + s * 0.2, cy + s * 0.05), (cx + s * 0.45, cy - s * 0.15),
               (cx + s * 0.45, cy + s * 0.3)], fill=c)
    d.rectangle([cx - s * 0.45, cy + s * 0.3, cx + s * 0.45, cy + s * 0.42],
                fill=c)


def pic_ball(d, cx, cy, s, c):
    r = s * 0.42
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=c,
              width=max(2, int(s / 10)))
    d.polygon([(cx, cy - s * 0.14), (cx + s * 0.14, cy - s * 0.04),
               (cx + s * 0.09, cy + s * 0.13), (cx - s * 0.09, cy + s * 0.13),
               (cx - s * 0.14, cy - s * 0.04)], fill=c)
    for ang in (90, 210, 330):
        import math
        x2 = cx + r * 0.9 * math.cos(math.radians(ang))
        y2 = cy - r * 0.9 * math.sin(math.radians(ang))
        d.line([(cx, cy - s * 0.14), (x2, y2)], fill=c,
               width=max(2, int(s / 16)))


def pic_house(d, cx, cy, s, c):
    d.polygon([(cx - s * 0.45, cy), (cx, cy - s * 0.42),
               (cx + s * 0.45, cy)], fill=c)
    d.rectangle([cx - s * 0.32, cy, cx + s * 0.32, cy + s * 0.42], fill=c)
    d.rectangle([cx - s * 0.09, cy + s * 0.14, cx + s * 0.09, cy + s * 0.42],
                fill=WHITE)


def pic_drone(d, cx, cy, s, c):
    d.ellipse([cx - s * 0.14, cy - s * 0.1, cx + s * 0.14, cy + s * 0.1],
              fill=c)
    for dx, dy in [(-s * 0.38, -s * 0.3), (s * 0.38, -s * 0.3),
                   (-s * 0.38, s * 0.3), (s * 0.38, s * 0.3)]:
        d.line([(cx, cy), (cx + dx, cy + dy)], fill=c,
               width=max(2, int(s / 14)))
        d.ellipse([cx + dx - s * 0.13, cy + dy - s * 0.05,
                   cx + dx + s * 0.13, cy + dy + s * 0.05], outline=c,
                  width=max(2, int(s / 14)))


def pic_exit(d, cx, cy, s, c):
    d.rectangle([cx - s * 0.45, cy - s * 0.35, cx + s * 0.15, cy + s * 0.35],
                outline=c, width=max(2, int(s / 12)))
    d.line([(cx - s * 0.15, cy), (cx + s * 0.42, cy)], fill=c,
           width=max(3, int(s / 10)))
    d.polygon([(cx + s * 0.42, cy), (cx + s * 0.18, cy - s * 0.14),
               (cx + s * 0.18, cy + s * 0.14)], fill=c)


def pic_mine(d, cx, cy, s, c):
    r = s * 0.26
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c)
    for ang in range(0, 360, 45):
        import math
        x1 = cx + r * 0.9 * math.cos(math.radians(ang))
        y1 = cy - r * 0.9 * math.sin(math.radians(ang))
        x2 = cx + r * 1.45 * math.cos(math.radians(ang))
        y2 = cy - r * 1.45 * math.sin(math.radians(ang))
        d.line([(x1, y1), (x2, y2)], fill=c, width=max(2, int(s / 12)))


PICS = {
    "bars": pic_bars, "flame": pic_flame, "rocket": pic_rocket,
    "chart_down": pic_chart_down, "jet": pic_jet, "ship": pic_ship,
    "satellite": pic_satellite, "gavel": pic_gavel, "flag": pic_flag,
    "people": pic_people, "storm": pic_storm, "boat": pic_boat,
    "globe": pic_globe, "train": pic_train, "percent": pic_percent,
    "pick": pic_pick, "target": pic_target, "quake": pic_quake,
    "guitar": pic_guitar, "film": pic_film, "smoke": pic_smoke,
    "scales": pic_scales, "wheat": pic_wheat, "crown": pic_crown,
    "ball": pic_ball, "house": pic_house, "drone": pic_drone,
    "exit": pic_exit, "mine": pic_mine,
}

# ---------------------------------------------------------------- layout

M = 16          # outer margin
MAST_H = 88     # masthead band
GAP = 12
LEAD_H = 186
T2_H = 172
LEG_H = 34


def card(d, box, fill=CARD):
    d.rounded_rectangle(box, radius=6, fill=fill, outline=BORDER, width=1)


def draw():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ------------------------------------------------------
    d.rectangle([0, 0, W, MAST_H], fill=INK)
    d.rectangle([0, MAST_H - 4, W, MAST_H], fill=RED)
    f_date = font(BOLD, 42)
    f_sub = font(BOLD, 17)
    text(d, (24, 14), "FRIDAY 27 NOVEMBER 2026", f_date, fill=WHITE)
    text(d, (26, 60), "T H E   W O R L D   I N   O N E   D A Y", f_sub,
         fill=CREAM)
    # small red square bullet at the right of the masthead
    d.rectangle([W - 52, 28, W - 28, 52], fill=RED)

    # ---- lead tile -----------------------------------------------------
    y0 = MAST_H + GAP
    x0, x1 = M, W - M
    d.rounded_rectangle([x0, y0, x1, y0 + LEAD_H], radius=8, fill=RED)
    d.rounded_rectangle([x0, y0, x0 + 14, y0 + LEAD_H], radius=8, fill=RED_DARK)
    d.rectangle([x0 + 7, y0, x0 + 14, y0 + LEAD_H], fill=RED_DARK)
    f_tag = font(BOLD, 14)
    f_lead = font(BOLD, 36)
    f_fact = font(REG, 18)
    text(d, (x0 + 30, y0 + 22), LEAD["tag"], f_tag, fill=(255, 205, 200))
    lead_lines = wrap(d, LEAD["headline"], f_lead, 640)
    ly = y0 + 52
    for ln in lead_lines:
        text(d, (x0 + 30, ly), ln, f_lead, fill=WHITE)
        ly += 44
    text(d, (x0 + 30, ly + 6), LEAD["fact"], f_fact, fill=(255, 217, 212))
    # big bar-chart pictogram on the right of the lead tile
    PICS["bars"](d, x1 - 110, y0 + LEAD_H / 2 + 6, 130, WHITE)

    # ---- tier 2: four medium tiles ------------------------------------
    y0 = MAST_H + GAP + LEAD_H + GAP
    cols, gut = 4, 12
    tw = (W - 2 * M - (cols - 1) * gut) // cols
    f_t2 = font(BOLD, 18)
    f_t2f = font(REG, 13)
    for i, s in enumerate(TIER2):
        tx0 = M + i * (tw + gut)
        tx1 = tx0 + tw
        col = REGIONS[s["region"]]
        card(d, [tx0, y0, tx1, y0 + T2_H])
        d.rectangle([tx0 + 6, y0, tx1 - 6, y0 + 7], fill=col)
        PICS[s["pic"]](d, tx0 + 40, y0 + 52, 46, col)
        lines = wrap(d, s["headline"], f_t2, tw - 24)
        hy = y0 + 84
        for ln in lines[:2]:
            text(d, (tx0 + 12, hy), ln, f_t2)
            hy += 23
        text(d, (tx0 + 12, y0 + T2_H - 26), s["fact"], f_t2f, fill=MUTED)

    # ---- tier 3: 8 x 4 grid of small tiles ----------------------------
    y0 = MAST_H + GAP + LEAD_H + GAP + T2_H + GAP
    cols, rows, gut = 8, 4, 8
    tw = (W - 2 * M - (cols - 1) * gut) // cols
    avail_h = (H - M - LEG_H - GAP) - y0
    th = (avail_h - (rows - 1) * gut) // rows
    f_t3 = font(BOLD, 12)
    f_t3f = font(REG, 9)
    for idx, s in enumerate(TIER3):
        r, cidx = divmod(idx, cols)
        tx0 = M + cidx * (tw + gut)
        ty0 = y0 + r * (th + gut)
        tx1, ty1 = tx0 + tw, ty0 + th
        col = REGIONS[s["region"]]
        card(d, [tx0, ty0, tx1, ty1])
        d.rectangle([tx0 + 5, ty0, tx1 - 5, ty0 + 5], fill=col)
        PICS[s["pic"]](d, tx0 + tw / 2, ty0 + 30, 30, col)
        # shrink the headline font until the longest word fits the tile
        hf = f_t3
        for size in (12, 11, 10):
            hf = font(BOLD, size)
            longest = max(s["headline"].split(),
                          key=lambda w: d.textlength(w, font=hf))
            if d.textlength(longest, font=hf) <= tw - 14:
                break
        lines = wrap(d, s["headline"], hf, tw - 14)
        hy = ty0 + 52
        for ln in lines[:3]:
            text(d, (tx0 + 7, hy), ln, hf)
            hy += 15
        fact = s["fact"]
        while d.textlength(fact, font=f_t3f) > tw - 14 and len(fact) > 3:
            fact = fact[:-2] + "…"
        text(d, (tx0 + 7, ty1 - 16), fact, f_t3f, fill=MUTED)

    # ---- legend strip --------------------------------------------------
    ly = H - M - LEG_H
    d.line([(M, ly), (W - M, ly)], fill=BORDER, width=1)
    f_leg = font(BOLD, 12)
    lx = M
    text(d, (lx, ly + 10), "REGIONS", f_leg, fill=MUTED)
    lx += d.textlength("REGIONS", font=f_leg) + 16
    f_leg2 = font(REG, 12)
    for name, col in REGIONS.items():
        d.rectangle([lx, ly + 12, lx + 12, ly + 24], fill=col)
        lx += 17
        text(d, (lx, ly + 10), name, f_leg2)
        lx += d.textlength(name, font=f_leg2) + 16

    img.save(OUT, format="PNG")
    print(f"wrote {OUT}: {img.size[0]}x{img.size[1]}")


if __name__ == "__main__":
    draw()
