#!/usr/bin/env python3
"""One-page newspaper front page for Friday 27 November 2026.

Draws a 1024x1024 PNG with PIL only: a paper background, a black
masthead, one red lead story, four medium stories, and a 32-tile grid.
Every tile carries a region colour chip, a short headline, one fact line
and a small geometric pictogram. No photographs, no generated art, no
logos. Deterministic: the same code always writes the same bytes.
"""

from PIL import Image, ImageDraw, ImageFont
import math

# --- canvas -----------------------------------------------------------------
SIDE = 1024
OUTFILE = "entry.png"
MARGIN = 16
GUTTER = 12
MASTHEAD_H = 88
LEAD_H = 186
SECOND_H = 172
LEGEND_H = 34

# --- colours ----------------------------------------------------------------
C = {
    "paper": (247, 243, 234),
    "ink": (28, 26, 23),
    "card": (255, 253, 248),
    "edge": (217, 210, 194),
    "dim": (110, 104, 92),
    "red": (179, 32, 44),
    "red_deep": (141, 22, 34),
    "red_soft": (255, 205, 200),
    "red_pale": (255, 217, 212),
    "white": (255, 255, 255),
    "cream": (216, 210, 196),
    "amber": (217, 119, 6),
}

REGION_COLOURS = [
    ("Americas", (37, 99, 235)),
    ("Europe", (124, 58, 237)),
    ("Middle East", (217, 119, 6)),
    ("Africa", (5, 150, 105)),
    ("Asia", (219, 39, 119)),
    ("Oceania", (8, 145, 178)),
    ("Culture", (100, 116, 139)),
    ("World", (120, 113, 108)),
]
REGION = dict(REGION_COLOURS)

# --- stories ----------------------------------------------------------------
# Each story is (region, headline, fact, icon). Headlines are kept short
# enough to fit their tile; facts are a single short line.
LEAD = ("Americas", "WORLD HITS BACK AT US TARIFFS",
        "Japan, Singapore, Brazil protest new levies", "bars")

SECOND = [
    ("Middle East", "HOUTHIS HIT JAZAN REFINERY",
     "1 worker killed; 50 targets hit", "flame"),
    ("Middle East", "TRUMP: VICTORY AT HAND IN IRAN",
     "Offers Tehran a deal", "rocket"),
    ("Asia", "NVIDIA HALTS CHIP SHIPMENTS",
     "4 SE Asian nations hit", "globe"),
    ("Oceania", "NZ COALITION LOSES MAJORITY",
     "65 of 130 seats; talks loom", "scales"),
]

SMALL = [
    ("Middle East", "IRAN DENIES KUWAIT DRONE HIT",
     "2 Italians killed", "target"),
    ("Middle East", "ERDOGAN SIGNS DEFENCE PACT",
     "Trilateral pact", "flag"),
    ("Middle East", "ISRAELI STRIKES HIT GAZA",
     "5 homes destroyed", "target"),
    ("Middle East", "IRAQ SHUTS 2 BORDER CROSSINGS",
     "Kurdistan, Syria, Iran", "flag"),
    ("Europe", "DRONES HIT ST PETERSBURG",
     "Air traffic disrupted", "jet"),
    ("Europe", "DRONE ENTERS LATVIA AIRSPACE",
     "Armed forces confirm", "drone"),
    ("Europe", "UK CONDEMNS KUWAIT DRONE HIT",
     "2 Italians killed", "gavel"),
    ("Asia", "CHINA INDUSTRIAL PROFITS +20%",
     "October, 5-month high", "bars"),
    ("Asia", "CHINA DRILLS TAIWAN LANDING",
     "Floating bridge, 800 m", "ship"),
    ("Asia", "BEIJING SLAMS TOKYO",
     "Weapons dispute", "gavel"),
    ("Asia", "HONG KONG MARKS FIRE ANNIVERSARY",
     "168 killed, 1 yr on", "flame"),
    ("Asia", "INDIA CONGRESS MARCHES",
     "Vote-theft protests", "people"),
    ("Asia", "INDIA MEGA-WEDDING DRAWS 400,000",
     "Helipads, 500 chefs", "crown"),
    ("Asia", "BANGKOK REFINERY BLAST",
     "9 injured", "flame"),
    ("Asia", "DELHI AIR STAYS 'POOR'",
     "AQI 228", "smoke"),
    ("Asia", "HETERO SHIPS HIV DRUG TO AFRICA",
     "Prevention drug", "ship"),
    ("Asia", "BANGLADESH WORKERS CLASH",
     "Over low wages", "people"),
    ("Asia", "CHINA UNVEILS FARM AI MODEL",
     "Tianji, agriculture first", "wheat"),
    ("Asia", "PAKISTAN TO HOST DEFENCE TALKS",
     "Saudi, Turkey pact", "flag"),
    ("Americas", "US ARMY LAUNCHES HYPERSONICS",
     "Dark Eagle first", "rocket"),
    ("Americas", "NY THANKSGIVING STORM CHAOS",
     "Emergency declared", "storm"),
    ("Americas", "ARGENTINA BANS MONEY PRINTING",
     "Central bank curbed", "percent"),
    ("Africa", "EBOLA IN CONGO HITS 12,000",
     "Responders evacuate", "globe"),
    ("Africa", "SUDAN REJECTS TALKS",
     "Dialogue plan refused", "scales"),
    ("Europe", "LILLE STUN BAYERN 2–1",
     "League shock", "ball"),
    ("Europe", "REAL MADRID HIT PSV 5–1",
     "Bellingham goal", "ball"),
    ("Europe", "GORDON IS PLAYER OF THE WEEK",
     "Beats Mbappé", "crown"),
    ("Oceania", "AUSTRALIA PASSES SAFETY LAW",
     "Big Tech fined", "gavel"),
    ("Oceania", "NZ DOLLAR AT 17-YEAR LOW",
     "Up after count", "chart_down"),
    ("Culture", "TAIWAN AI IMAGE ROW",
     "Election deepfake", "film"),
    ("Culture", "SAMAY RAINA: 1M YOUTUBE MEMBERS",
     "First ever", "film"),
    ("World", "SHIPPING TO FLATLINE IN 2026",
     "UN agency warns", "ship"),
]

# --- fonts ------------------------------------------------------------------
DEJAVU = "/usr/share/fonts/truetype/dejavu/"


def _font(bold, size):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(DEJAVU + name, size)


# --- text helpers -----------------------------------------------------------
def _wrap(draw, text, font, width):
    """Split text into lines that fit `width` (greedy word wrap)."""
    words = text.split()
    lines, current = [], ""
    for word in words:
        trial = f"{current} {word}".strip()
        if draw.textlength(trial, font=font) <= width:
            current = trial
        elif current:
            lines.append(current)
            current = word
        else:
            current = word
    if current:
        lines.append(current)
    return lines


def _put(draw, xy, s, font, fill, anchor="la"):
    draw.text(xy, s, font=font, fill=fill, anchor=anchor)


def _fit_headline(draw, headline, width, sizes=(12, 11, 10)):
    """Pick the largest bold size whose longest word fits `width`."""
    chosen = _font(True, sizes[-1])
    for size in sizes:
        trial = _font(True, size)
        longest = max(headline.split(),
                      key=lambda w: draw.textlength(w, font=trial))
        chosen = trial
        if draw.textlength(longest, font=trial) <= width:
            break
    return chosen


def _shorten(draw, text, font, width):
    """Trim a fact line with an ellipsis until it fits `width`."""
    while draw.textlength(text, font=font) > width and len(text) > 3:
        text = text[:-2] + "…"
    return text

# --- pictograms --------------------------------------------------------------
# Every icon is drawn from plain PIL shapes. Each takes (draw, cx, cy, s,
# colour); s is the rough size of the bounding box, (cx, cy) its centre.

def _bars(d, cx, cy, s, c):
    # three rising bars with an upward arrow over them
    bw = s * 0.22
    base = cy + s * 0.42
    for i, frac in enumerate((0.35, 0.62, 0.92)):
        x = cx - s * 0.48 + i * bw * 1.35
        d.rectangle([x, base - s * frac, x + bw, base], fill=c)
    d.line([(cx - s * 0.5, cy - s * 0.05), (cx + s * 0.42, cy - s * 0.5)],
           fill=c, width=max(3, int(s * 0.09)))
    d.polygon([(cx + s * 0.42, cy - s * 0.62), (cx + s * 0.52, cy - s * 0.32),
               (cx + s * 0.28, cy - s * 0.38)], fill=c)


def _flame(d, cx, cy, s, c):
    # a flame built from two stacked ellipses, pale core inside
    d.ellipse([cx - s * 0.3, cy - s * 0.42, cx + s * 0.3, cy + s * 0.42],
              fill=c)
    d.ellipse([cx - s * 0.34, cy - s * 0.02, cx + s * 0.34, cy + s * 0.48],
              fill=c)
    d.ellipse([cx - s * 0.13, cy + s * 0.02, cx + s * 0.13, cy + s * 0.34],
              fill=C["white"])


def _rocket(d, cx, cy, s, c):
    # upright rocket: round body, nose cone, side fins, orange exhaust
    w = s * 0.3
    d.rounded_rectangle([cx - w / 2, cy - s * 0.32, cx + w / 2,
                         cy + s * 0.28], radius=int(w * 0.4), fill=c)
    d.polygon([(cx - w / 2, cy - s * 0.3), (cx + w / 2, cy - s * 0.3),
               (cx, cy - s * 0.52)], fill=c)
    d.polygon([(cx - w / 2, cy + s * 0.1), (cx - w, cy + s * 0.4),
               (cx - w / 2, cy + s * 0.28)], fill=c)
    d.polygon([(cx + w / 2, cy + s * 0.1), (cx + w, cy + s * 0.4),
               (cx + w / 2, cy + s * 0.28)], fill=c)
    d.ellipse([cx - w * 0.3, cy - s * 0.16, cx + w * 0.3, cy + s * 0.04],
              fill=C["white"])
    d.polygon([(cx - w * 0.32, cy + s * 0.3), (cx + w * 0.32, cy + s * 0.3),
               (cx, cy + s * 0.55)], fill=C["amber"])


def _chart_down(d, cx, cy, s, c):
    # axes and a falling line with a down arrowhead
    lw = max(2, int(s * 0.07))
    d.line([(cx - s * 0.45, cy + s * 0.45), (cx + s * 0.45, cy + s * 0.45)],
           fill=c, width=lw)
    d.line([(cx - s * 0.45, cy + s * 0.45), (cx - s * 0.45, cy - s * 0.45)],
           fill=c, width=lw)
    pts = [(cx - s * 0.38, cy - s * 0.32), (cx - s * 0.12, cy - s * 0.08),
           (cx + s * 0.1, cy - s * 0.24), (cx + s * 0.38, cy + s * 0.3)]
    d.line(pts, fill=c, width=max(3, int(s * 0.1)), joint="curve")
    d.polygon([(cx + s * 0.38, cy + s * 0.3), (cx + s * 0.38, cy + s * 0.04),
               (cx + s * 0.16, cy + s * 0.3)], fill=c)


def _jet(d, cx, cy, s, c):
    # top-view jet: long body, swept wings, tail fins
    d.polygon([(cx - s * 0.5, cy - s * 0.06), (cx + s * 0.3, cy - s * 0.06),
               (cx + s * 0.52, cy), (cx + s * 0.3, cy + s * 0.06),
               (cx - s * 0.5, cy + s * 0.06)], fill=c)
    d.polygon([(cx - s * 0.05, cy - s * 0.05), (cx + s * 0.14, cy - s * 0.44),
               (cx + s * 0.28, cy - s * 0.42), (cx + s * 0.16, cy - s * 0.04)],
              fill=c)
    d.polygon([(cx - s * 0.05, cy + s * 0.05), (cx + s * 0.14, cy + s * 0.44),
               (cx + s * 0.28, cy + s * 0.42), (cx + s * 0.16, cy + s * 0.04)],
              fill=c)
    d.polygon([(cx - s * 0.5, cy - s * 0.05), (cx - s * 0.36, cy - s * 0.3),
               (cx - s * 0.26, cy - s * 0.26), (cx - s * 0.32, cy - s * 0.04)],
              fill=c)
    d.polygon([(cx - s * 0.5, cy + s * 0.05), (cx - s * 0.36, cy + s * 0.3),
               (cx - s * 0.26, cy + s * 0.26), (cx - s * 0.32, cy + s * 0.04)],
              fill=c)


def _ship(d, cx, cy, s, c):
    # cargo ship: hull, stacked containers, one wave line
    d.polygon([(cx - s * 0.48, cy - s * 0.05), (cx + s * 0.48, cy - s * 0.05),
               (cx + s * 0.34, cy + s * 0.28), (cx - s * 0.34, cy + s * 0.28)],
              fill=c)
    d.rectangle([cx - s * 0.3, cy - s * 0.34, cx - s * 0.02, cy - s * 0.06],
                fill=c)
    d.rectangle([cx + s * 0.02, cy - s * 0.28, cx + s * 0.3, cy - s * 0.06],
                fill=c)
    d.line([(cx - s * 0.5, cy + s * 0.42), (cx + s * 0.5, cy + s * 0.42)],
           fill=c, width=max(2, int(s * 0.08)))


def _satellite(d, cx, cy, s, c):
    # boxy satellite with two panel wings and a dish stalk
    d.rectangle([cx - s * 0.15, cy - s * 0.15, cx + s * 0.15, cy + s * 0.15],
                fill=c)
    for sign in (-1, 1):
        x0 = cx + sign * s * 0.2
        x1 = cx + sign * s * 0.5
        d.rectangle([min(x0, x1), cy - s * 0.09, max(x0, x1), cy + s * 0.09],
                    outline=c, width=max(2, int(s * 0.09)))
    d.line([(cx, cy - s * 0.15), (cx + s * 0.22, cy - s * 0.4)], fill=c,
           width=max(2, int(s * 0.09)))
    d.ellipse([cx + s * 0.14, cy - s * 0.5, cx + s * 0.32, cy - s * 0.32],
              outline=c, width=max(2, int(s * 0.09)))


def _gavel(d, cx, cy, s, c):
    # gavel head on a diagonal handle, striking a base line
    d.line([(cx - s * 0.28, cy + s * 0.38), (cx + s * 0.32, cy - s * 0.22)],
           fill=c, width=max(3, int(s * 0.1)))
    d.polygon([(cx - s * 0.42, cy - s * 0.34), (cx - s * 0.06, cy - s * 0.5),
               (cx + s * 0.08, cy - s * 0.3), (cx - s * 0.28, cy - s * 0.14)],
              fill=c)
    d.line([(cx - s * 0.5, cy + s * 0.48), (cx + s * 0.5, cy + s * 0.48)],
           fill=c, width=max(2, int(s * 0.08)))


def _flag(d, cx, cy, s, c):
    # flag on a pole, waving right
    d.line([(cx - s * 0.25, cy - s * 0.48), (cx - s * 0.25, cy + s * 0.48)],
           fill=c, width=max(2, int(s * 0.08)))
    d.polygon([(cx - s * 0.25, cy - s * 0.48), (cx + s * 0.48, cy - s * 0.26),
               (cx - s * 0.25, cy - s * 0.04)], fill=c)


def _people(d, cx, cy, s, c):
    # three heads over one shared shoulder arc
    for dx, dy, r in ((-s * 0.22, -s * 0.2, s * 0.15),
                      (s * 0.2, -s * 0.22, s * 0.13),
                      (0, s * 0.06, s * 0.16)):
        d.ellipse([cx + dx - r, cy + dy - r, cx + dx + r, cy + dy + r],
                  fill=c)
    d.arc([cx - s * 0.44, cy + s * 0.04, cx + s * 0.44, cy + s * 0.56],
          start=180, end=360, fill=c, width=max(3, int(s * 0.1)))


def _storm(d, cx, cy, s, c):
    # rain cloud with one lightning bolt
    d.ellipse([cx - s * 0.44, cy - s * 0.2, cx - s * 0.04, cy + s * 0.14],
              fill=c)
    d.ellipse([cx - s * 0.2, cy - s * 0.36, cx + s * 0.26, cy + s * 0.1],
              fill=c)
    d.ellipse([cx + s * 0.06, cy - s * 0.18, cx + s * 0.46, cy + s * 0.14],
              fill=c)
    d.polygon([(cx + s * 0.06, cy + s * 0.1), (cx - s * 0.08, cy + s * 0.3),
               (cx + s * 0.08, cy + s * 0.3), (cx - s * 0.02, cy + s * 0.52)],
              fill=C["amber"])


def _boat(d, cx, cy, s, c):
    # small sailboat: hull, mast, triangular sail
    d.polygon([(cx - s * 0.44, cy + s * 0.08), (cx + s * 0.44, cy + s * 0.08),
               (cx + s * 0.3, cy + s * 0.34), (cx - s * 0.3, cy + s * 0.34)],
              fill=c)
    d.line([(cx, cy + s * 0.08), (cx, cy - s * 0.42)], fill=c,
           width=max(2, int(s * 0.08)))
    d.polygon([(cx, cy - s * 0.42), (cx + s * 0.38, cy - s * 0.02),
               (cx, cy - s * 0.02)], fill=c)


def _globe(d, cx, cy, s, c):
    # wireframe globe: outer circle, inner meridian, equator
    r = s * 0.42
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=c,
              width=max(2, int(s * 0.08)))
    d.ellipse([cx - r * 0.45, cy - r, cx + r * 0.45, cy + r], outline=c,
              width=max(2, int(s * 0.1)))
    d.line([(cx - r, cy), (cx + r, cy)], fill=c, width=max(2, int(s * 0.1)))


def _train(d, cx, cy, s, c):
    # front of a train: body, window, two wheels, rail
    d.rounded_rectangle([cx - s * 0.3, cy - s * 0.32, cx + s * 0.3,
                         cy + s * 0.22], radius=int(s * 0.06), fill=c)
    d.rectangle([cx - s * 0.18, cy - s * 0.2, cx + s * 0.18, cy], fill=C["white"])
    for wx in (-s * 0.18, s * 0.18):
        d.ellipse([cx + wx - s * 0.07, cy + s * 0.22, cx + wx + s * 0.07,
                   cy + s * 0.36], fill=c)
    d.line([(cx - s * 0.5, cy + s * 0.44), (cx + s * 0.5, cy + s * 0.44)],
           fill=c, width=max(2, int(s * 0.09)))


def _percent(d, cx, cy, s, c):
    d.text((cx, cy), "%", font=_font(True, int(s * 0.95)), fill=c,
           anchor="mm")


def _pick(d, cx, cy, s, c):
    # two mountain peaks with a diagonal climbing line
    d.polygon([(cx - s * 0.46, cy + s * 0.4), (cx - s * 0.12, cy - s * 0.32),
               (cx + s * 0.22, cy + s * 0.4)], fill=c)
    d.polygon([(cx + s * 0.08, cy + s * 0.4), (cx + s * 0.3, cy - s * 0.06),
               (cx + s * 0.5, cy + s * 0.4)], fill=c)
    d.line([(cx - s * 0.3, cy - s * 0.42), (cx + s * 0.34, cy + s * 0.1)],
           fill=c, width=max(3, int(s * 0.1)))


def _target(d, cx, cy, s, c):
    # concentric rings with a solid centre dot
    for r in (s * 0.45, s * 0.28, s * 0.11):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=c,
                  width=max(2, int(s * 0.08)))
    d.ellipse([cx - s * 0.06, cy - s * 0.06, cx + s * 0.06, cy + s * 0.06],
              fill=c)


def _quake(d, cx, cy, s, c):
    # jagged crack line over a ground line
    pts = [(cx - s * 0.42, cy - s * 0.34), (cx - s * 0.16, cy - s * 0.04),
           (cx - s * 0.3, cy + s * 0.16), (cx, cy + s * 0.36),
           (cx + s * 0.2, cy + s * 0.06), (cx + s * 0.42, cy - s * 0.24)]
    d.line(pts, fill=c, width=max(3, int(s * 0.1)), joint="curve")
    d.line([(cx - s * 0.36, cy + s * 0.42), (cx + s * 0.36, cy + s * 0.42)],
           fill=c, width=max(2, int(s * 0.09)))


def _guitar(d, cx, cy, s, c):
    # guitar: round body with sound hole, neck, head
    d.ellipse([cx - s * 0.3, cy - s * 0.06, cx + s * 0.12, cy + s * 0.44],
              fill=c)
    d.ellipse([cx - s * 0.08, cy + s * 0.12, cx + s * 0.06, cy + s * 0.26],
              fill=C["white"])
    d.rectangle([cx - s * 0.06, cy - s * 0.44, cx + s * 0.06, cy - s * 0.02],
                fill=c)
    d.rectangle([cx - s * 0.1, cy - s * 0.52, cx + s * 0.1, cy - s * 0.42],
                fill=c)


def _film(d, cx, cy, s, c):
    # film strip with a play triangle
    d.rectangle([cx - s * 0.42, cy - s * 0.24, cx + s * 0.42, cy + s * 0.36],
                outline=c, width=max(2, int(s * 0.08)))
    d.line([(cx - s * 0.42, cy - s * 0.24), (cx + s * 0.42, cy - s * 0.24)],
           fill=c, width=max(3, int(s * 0.1)))
    for x in (-s * 0.3, -s * 0.1, s * 0.1, s * 0.3):
        d.line([(cx + x, cy - s * 0.24), (cx + x + s * 0.12, cy - s * 0.42)],
               fill=c, width=max(2, int(s * 0.09)))
    d.polygon([(cx - s * 0.12, cy - s * 0.06), (cx - s * 0.12, cy + s * 0.24),
               (cx + s * 0.2, cy + s * 0.09)], fill=c)


def _smoke(d, cx, cy, s, c):
    # three puffs of smoke over a base line
    d.ellipse([cx - s * 0.44, cy - s * 0.14, cx - s * 0.06, cy + s * 0.2],
              fill=c)
    d.ellipse([cx - s * 0.16, cy - s * 0.3, cx + s * 0.3, cy + s * 0.12],
              fill=c)
    d.ellipse([cx + s * 0.1, cy - s * 0.12, cx + s * 0.44, cy + s * 0.2],
              fill=c)
    d.line([(cx - s * 0.4, cy + s * 0.38), (cx + s * 0.4, cy + s * 0.38)],
           fill=c, width=max(2, int(s * 0.08)))


def _scales(d, cx, cy, s, c):
    # balance scales: post, beam, two hanging pans
    d.line([(cx, cy - s * 0.4), (cx, cy + s * 0.4)], fill=c,
           width=max(2, int(s * 0.08)))
    d.line([(cx - s * 0.42, cy - s * 0.28), (cx + s * 0.42, cy - s * 0.28)],
           fill=c, width=max(2, int(s * 0.08)))
    for dx in (-s * 0.42, s * 0.42):
        d.line([(cx + dx, cy - s * 0.28), (cx + dx, cy + s * 0.04)], fill=c,
               width=max(2, int(s * 0.1)))
        d.arc([cx + dx - s * 0.16, cy - s * 0.06, cx + dx + s * 0.16,
               cy + s * 0.28], start=0, end=180, fill=c,
              width=max(2, int(s * 0.08)))
    d.line([(cx - s * 0.3, cy + s * 0.42), (cx + s * 0.3, cy + s * 0.42)],
           fill=c, width=max(2, int(s * 0.08)))


def _wheat(d, cx, cy, s, c):
    # wheat stalk: stem with paired grains and a tip grain
    d.line([(cx, cy - s * 0.42), (cx, cy + s * 0.5)], fill=c,
           width=max(2, int(s * 0.08)))
    for dy in (-s * 0.32, -s * 0.12, s * 0.08):
        d.ellipse([cx - s * 0.2, cy + dy - s * 0.07, cx - s * 0.02,
                   cy + dy + s * 0.07], fill=c)
        d.ellipse([cx + s * 0.02, cy + dy - s * 0.07, cx + s * 0.2,
                   cy + dy + s * 0.07], fill=c)
    d.ellipse([cx - s * 0.08, cy - s * 0.5, cx + s * 0.08, cy - s * 0.34],
              fill=c)


def _crown(d, cx, cy, s, c):
    # crown: three points over a band
    d.polygon([(cx - s * 0.45, cy + s * 0.3), (cx - s * 0.45, cy - s * 0.14),
               (cx - s * 0.2, cy + s * 0.06), (cx, cy - s * 0.34),
               (cx + s * 0.2, cy + s * 0.06), (cx + s * 0.45, cy - s * 0.14),
               (cx + s * 0.45, cy + s * 0.3)], fill=c)
    d.rectangle([cx - s * 0.45, cy + s * 0.3, cx + s * 0.45, cy + s * 0.42],
                fill=c)


def _ball(d, cx, cy, s, c):
    # football: outer circle, centre pentagon, three seams
    r = s * 0.42
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=c,
              width=max(2, int(s * 0.1)))
    d.polygon([(cx, cy - s * 0.14), (cx + s * 0.14, cy - s * 0.04),
               (cx + s * 0.09, cy + s * 0.13), (cx - s * 0.09, cy + s * 0.13),
               (cx - s * 0.14, cy - s * 0.04)], fill=c)
    for ang in (90, 210, 330):
        x2 = cx + r * 0.9 * math.cos(math.radians(ang))
        y2 = cy - r * 0.9 * math.sin(math.radians(ang))
        d.line([(cx, cy - s * 0.14), (x2, y2)], fill=c,
               width=max(2, int(s * 0.1)))


def _house(d, cx, cy, s, c):
    # house: triangular roof, body, white door
    d.polygon([(cx - s * 0.45, cy), (cx, cy - s * 0.42),
               (cx + s * 0.45, cy)], fill=c)
    d.rectangle([cx - s * 0.32, cy, cx + s * 0.32, cy + s * 0.42], fill=c)
    d.rectangle([cx - s * 0.09, cy + s * 0.14, cx + s * 0.09, cy + s * 0.42],
                fill=C["white"])


def _drone(d, cx, cy, s, c):
    # quadcopter: centre body, four arms, four rotor rings
    d.ellipse([cx - s * 0.14, cy - s * 0.1, cx + s * 0.14, cy + s * 0.1],
              fill=c)
    for dx, dy in ((-s * 0.38, -s * 0.3), (s * 0.38, -s * 0.3),
                   (-s * 0.38, s * 0.3), (s * 0.38, s * 0.3)):
        d.line([(cx, cy), (cx + dx, cy + dy)], fill=c,
               width=max(2, int(s * 0.09)))
        d.ellipse([cx + dx - s * 0.13, cy + dy - s * 0.05,
                   cx + dx + s * 0.13, cy + dy + s * 0.05], outline=c,
                  width=max(2, int(s * 0.09)))


def _exit(d, cx, cy, s, c):
    # doorway with an arrow pointing out
    d.rectangle([cx - s * 0.45, cy - s * 0.35, cx + s * 0.15, cy + s * 0.35],
                outline=c, width=max(2, int(s * 0.08)))
    d.line([(cx - s * 0.15, cy), (cx + s * 0.42, cy)], fill=c,
           width=max(3, int(s * 0.1)))
    d.polygon([(cx + s * 0.42, cy), (cx + s * 0.18, cy - s * 0.14),
               (cx + s * 0.18, cy + s * 0.14)], fill=c)


def _mine(d, cx, cy, s, c):
    # sea mine: spiked circle
    r = s * 0.26
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c)
    for ang in range(0, 360, 45):
        x1 = cx + r * 0.9 * math.cos(math.radians(ang))
        y1 = cy - r * 0.9 * math.sin(math.radians(ang))
        x2 = cx + r * 1.45 * math.cos(math.radians(ang))
        y2 = cy - r * 1.45 * math.sin(math.radians(ang))
        d.line([(x1, y1), (x2, y2)], fill=c, width=max(2, int(s * 0.08)))


ICONS = {
    "bars": _bars, "flame": _flame, "rocket": _rocket,
    "chart_down": _chart_down, "jet": _jet, "ship": _ship,
    "satellite": _satellite, "gavel": _gavel, "flag": _flag,
    "people": _people, "storm": _storm, "boat": _boat,
    "globe": _globe, "train": _train, "percent": _percent,
    "pick": _pick, "target": _target, "quake": _quake,
    "guitar": _guitar, "film": _film, "smoke": _smoke,
    "scales": _scales, "wheat": _wheat, "crown": _crown,
    "ball": _ball, "house": _house, "drone": _drone,
    "exit": _exit, "mine": _mine,
}

# --- layout -----------------------------------------------------------------

def _card(draw, box):
    draw.rounded_rectangle(box, radius=6, fill=C["card"],
                           outline=C["edge"], width=1)


def _colour_bar(draw, x0, x1, y, colour):
    draw.rectangle([x0 + 6, y, x1 - 6, y + 7], fill=colour)


def _medium_tile(draw, box, story):
    """One of the four second-tier tiles."""
    region, headline, fact, icon = story
    x0, y0, x1, y1 = box
    colour = REGION[region]
    _card(draw, box)
    _colour_bar(draw, x0, x1, y0, colour)
    ICONS[icon](draw, x0 + 40, y0 + 52, 46, colour)
    head_font = _font(True, 18)
    lines = _wrap(draw, headline, head_font, (x1 - x0) - 24)
    hy = y0 + 84
    for line in lines[:2]:
        _put(draw, (x0 + 12, hy), line, head_font, C["ink"])
        hy += 23
    _put(draw, (x0 + 12, y1 - 26), fact, _font(False, 13), C["dim"])


def _small_tile(draw, box, story):
    """One tile of the 8x4 grid."""
    region, headline, fact, icon = story
    x0, y0, x1, y1 = box
    colour = REGION[region]
    _card(draw, box)
    _colour_bar(draw, x0, x1, y0, colour)
    tw = x1 - x0
    ICONS[icon](draw, x0 + tw / 2, y0 + 30, 30, colour)
    head_font = _fit_headline(draw, headline, tw - 14)
    lines = _wrap(draw, headline, head_font, tw - 14)
    hy = y0 + 52
    for line in lines[:3]:
        _put(draw, (x0 + 7, hy), line, head_font, C["ink"])
        hy += 15
    fact_font = _font(False, 9)
    _put(draw, (x0 + 7, y1 - 16),
         _shorten(draw, fact, fact_font, tw - 14), fact_font, C["dim"])


def render():
    img = Image.new("RGB", (SIDE, SIDE), C["paper"])
    d = ImageDraw.Draw(img)

    # ---- masthead ------------------------------------------------------
    d.rectangle([0, 0, SIDE, MASTHEAD_H], fill=C["ink"])
    d.rectangle([0, MASTHEAD_H - 4, SIDE, MASTHEAD_H], fill=C["red"])
    _put(d, (24, 14), "FRIDAY 27 NOVEMBER 2026", _font(True, 42), C["white"])
    _put(d, (26, 60), "T H E   W O R L D   I N   O N E   D A Y",
         _font(True, 17), C["cream"])
    d.rectangle([SIDE - 52, 28, SIDE - 28, 52], fill=C["red"])

    # ---- lead tile -----------------------------------------------------
    y0 = MASTHEAD_H + GUTTER
    x0, x1 = MARGIN, SIDE - MARGIN
    d.rounded_rectangle([x0, y0, x1, y0 + LEAD_H], radius=8, fill=C["red"])
    d.rounded_rectangle([x0, y0, x0 + 14, y0 + LEAD_H], radius=8,
                        fill=C["red_deep"])
    d.rectangle([x0 + 7, y0, x0 + 14, y0 + LEAD_H], fill=C["red_deep"])
    region, headline, fact, icon = LEAD
    _put(d, (x0 + 30, y0 + 22), "AMERICAS  ·  ECONOMY", _font(True, 14),
         C["red_soft"])
    lead_font = _font(True, 36)
    lead_lines = _wrap(d, headline, lead_font, 640)
    ly = y0 + 52
    for line in lead_lines:
        _put(d, (x0 + 30, ly), line, lead_font, C["white"])
        ly += 44
    _put(d, (x0 + 30, ly + 6), fact, _font(False, 18), C["red_pale"])
    ICONS[icon](d, x1 - 110, y0 + LEAD_H / 2 + 6, 130, C["white"])

    # ---- second tier: four medium tiles --------------------------------
    y0 = MASTHEAD_H + GUTTER + LEAD_H + GUTTER
    cols, gut = 4, 12
    tw = (SIDE - 2 * MARGIN - (cols - 1) * gut) // cols
    for i, story in enumerate(SECOND):
        tx0 = MARGIN + i * (tw + gut)
        _medium_tile(d, [tx0, y0, tx0 + tw, y0 + SECOND_H], story)

    # ---- third tier: 8 x 4 grid of small tiles -------------------------
    y0 = MASTHEAD_H + GUTTER + LEAD_H + GUTTER + SECOND_H + GUTTER
    cols, rows, gut = 8, 4, 8
    tw = (SIDE - 2 * MARGIN - (cols - 1) * gut) // cols
    avail_h = (SIDE - MARGIN - LEGEND_H - GUTTER) - y0
    th = (avail_h - (rows - 1) * gut) // rows
    for idx, story in enumerate(SMALL):
        r, cidx = divmod(idx, cols)
        tx0 = MARGIN + cidx * (tw + gut)
        ty0 = y0 + r * (th + gut)
        _small_tile(d, [tx0, ty0, tx0 + tw, ty0 + th], story)

    # ---- legend strip --------------------------------------------------
    ly = SIDE - MARGIN - LEGEND_H
    d.line([(MARGIN, ly), (SIDE - MARGIN, ly)], fill=C["edge"], width=1)
    label_font = _font(True, 12)
    name_font = _font(False, 12)
    lx = MARGIN
    _put(d, (lx, ly + 10), "REGIONS", label_font, C["dim"])
    lx += d.textlength("REGIONS", font=label_font) + 16
    for name, colour in REGION_COLOURS:
        d.rectangle([lx, ly + 12, lx + 12, ly + 24], fill=colour)
        lx += 17
        _put(d, (lx, ly + 10), name, name_font, C["ink"])
        lx += d.textlength(name, font=name_font) + 16

    img.save(OUTFILE, format="PNG")
    print(f"wrote {OUTFILE}: {img.size[0]}x{img.size[1]}")


if __name__ == "__main__":
    render()
