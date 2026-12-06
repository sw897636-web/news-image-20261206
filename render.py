#!/usr/bin/env python3
"""Render entry.png for make.fun news-image-20261206.

One image summing up the world's news of Sunday 6 December 2026.
Every fact and figure comes from research-news-image-20261206.md
(verified 6 Dec 2026, cutoff ~13:30 CST).

Two scheduled events with no outcome yet at press time (the F1 Abu
Dhabi Grand Prix race and Chess World Championship Game 10) appear as
TODAY preview mains, not as results: each cell says the event is
tonight and gives the live standings, never a winner. The other two
tonight events (SMAT final, Premier League derbies) are scheduled
items in ALSO ON and in the STILL TO COME TONIGHT box.

Every story cell carries a photo band (Wikimedia Commons CC /
public-domain photos, see photos.md). No cell uses a stand-in photo
of the wrong place: the three reused photos (Riyadh skyline, physical
Bitcoin, Knesset) show the same subject as the story they illustrate.
"""
import json
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
FONT_DIR = os.path.expanduser(
    "~/workspace/makefun/news-image-20261122-review/"
    "dejavu-fonts-ttf-2.37/ttf")


def _font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


def F_SERIF_B(s):
    return _font("DejaVuSerifCondensed-Bold.ttf", s)


def F_B(s):
    return _font("DejaVuSansCondensed-Bold.ttf", s)


def F_R(s):
    return _font("DejaVuSansCondensed.ttf", s)


BG = (247, 243, 232)
INK = (26, 26, 26)
BLUE = (20, 38, 76)
BLUE2 = (29, 78, 158)
RED = (158, 27, 27)
CELL_BG = (255, 255, 255)
CELL_BORDER = (201, 194, 178)
GRAY = (102, 102, 102)
GREEN = (30, 122, 52)
AMBER = (154, 106, 0)
ICON_BG = (220, 230, 242)
MAP_BG = (233, 237, 240)
STRIP_BG = (237, 230, 211)

# ---------------------------------------------------------------- stories
# n, region, icon, badge, headline, fact, why, source
STORIES = [
    (1, "SAUDI ARABIA", "missile", "OFFICIAL",
     "Riyadh drones downed",
     "Coalition downs 2 Houthi drones",
     "WHY: Red Sea war now aims at the capital",
     "Coalition statement + Arab News, Sun Dec 6"),
    (2, "THE GAMBIA", "bars", "OFFICIAL",
     "Barrow leads count",
     "Barrow 49.04%, 18.87% counted",
     "WHY: Incumbent ahead, short of a majority",
     "Partial count, 03:00 GMT Sun Dec 6"),
    (3, "INDIA", "paw", "CONFIRMED",
     "Man-eater spotted",
     "Tiger T37 in Chennai rescue centre",
     "WHY: Sighted in rescue centre, not yet caught",
     "Times of India + Mathrubhumi, Sun Dec 6"),
    (4, "MARKETS", "bitcoin", "CONFIRMED",
     "BTC steadies $44,014",
     "Low $40,833, steadies $44,014",
     "WHY: Bounced off the overnight low",
     "Finnhub/Binance snapshot, 05:31 UTC Sun"),
    (5, "AUSTRALIA", "island", "CONFIRMED",
     "Bondi: 16 dead",
     "Albanese: \u201cmore needs to be done\u201d",
     "WHY: PM speaks as antisemitism fight continues",
     "AFP + Straits Times, Sun Dec 6"),
    (6, "ISRAEL", "building", "CONFIRMED",
     "Eisenkot deadline",
     "Mandate expires tonight, 61 needed",
     "WHY: Tonight: a government, or the mandate ends",
     "Al Jazeera + Haaretz, Sun Dec 6"),
    (7, "USA", "lectern", "CONFIRMED",
     "Dems curb Iran funds",
     "Shutdown leverage on Iran funding",
     "WHY: Power of the purse to stop a war",
     "AP via TVNZ, published 04:46 UTC Sun"),
    (8, "MARKETS", "chart", "CONFIRMED",
     "US exchanges go 23h",
     "23h/day, 1h pause 20:00\u201321:00 ET",
     "WHY: Biggest US market-hours change in years",
     "Fast Company (Dec 4) + Nasdaq \u00b7 In effect Sun Dec 6"),
    (9, "AUSTRALIA", "fin", "SUSPECTED",
     "Suspected shark death",
     "Man in his 20s killed at Narooma",
     "WHY: Fatal surf on an unpatrolled beach",
     "Xinhua + AFP, Sun Dec 6"),
    (10, "UAE", "flag", "TODAY",
     "F1 decider tonight",
     "Tonight \u2014 Russell 282, Norris 274",
     "WHY: Title decided in the desert tonight",
     "formula1.com + FIA, race Sun Dec 6"),
    (11, "SWITZERLAND", "pawn", "TODAY",
     "Gukesh must win",
     "Game 10 vs Sindarov, trails 5.5\u20133.5",
     "WHY: Must beat Sindarov tonight to keep title alive",
     "chess.com + Sportstar, Sun Dec 6"),
    (12, "INDIA", "column", "CONFIRMED",
     "States to ratify quota",
     "7 states set to ratify; Bihar first",
     "WHY: Women\u2019s quota moves to the states",
     "Times Now + Moneycontrol, Sun Dec 6"),
    (13, "AUSTRALIA", "flame", "CONFIRMED",
     "Heatwave to top 40\u00b0C",
     "Fire bans in 9 South Australia areas",
     "WHY: Fire bans across South Australia + Victoria",
     "ABC + SMH, Sun Dec 6"),
]

NUMBERS = [
    ("2", "DRONES DOWNED \u00b7 RIYADH"),
    ("49.04%", "BARROW \u00b7 GAMBIA COUNT"),
    ("$40,833", "BITCOIN OVERNIGHT LOW"),
    ("23", "HOURS/DAY \u00b7 US TRADING"),
    ("16", "BONDI DEATHS (AFP)"),
    ("5.5\u20133.5", "SINDAROV\u2013GUKESH"),
]

ALSO_ON = [
    "Two die after charter boat capsizes off Victoria\u2019s Bellarine Peninsula",
    "Perth Bears coach Mal Meninga charged with drink-driving (0.081)",
    "Australian Open golf final round under way; Japanese contender leads",
    "Syed Mushtaq Ali Trophy final tonight: Baroda vs Andhra",
    "Premier League Sunday: north London derby + Tyne-Wear derby tonight",
    "Gambia final results expected Sunday night",
    "OpenAI, Anthropic: AI models found flaws in web encryption maths",
    "Bondi \u2018We Are One\u2019 remembrance concert tonight, 15,000 expected",
]

BADGE_STYLE = {
    "CONFIRMED": GREEN,
    "OFFICIAL": BLUE2,
    "CLAIM": AMBER,
    "TODAY": RED,
    "SUSPECTED": AMBER,
}

# ---------------------------------------------------------------- pictures
# Each story cell carries a 326x53 picture band at its top: a Wikimedia
# Commons (CC / public-domain) photo of the story's own subject (see
# photos.md), cropped with a vertical focus (0=top, 1=bottom; default
# 0.42, slightly above centre, where the subject usually sits).
PHOTO_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                         "photos")
PHOTO_FOCUS = {2: 0.5, 3: 0.5, 4: 0.5, 5: 0.4, 9: 0.5, 11: 0.5}


def _load_photos():
    photos = {}
    for n in range(1, 14):
        path = os.path.join(PHOTO_DIR, "%02d.jpg" % n)
        if not os.path.exists(path):
            print("MISSING photo #%d: %s" % (n, path))
            continue
        im = Image.open(path).convert("RGB")
        w, h = im.size
        tw, th = 326, 53
        scale = max(tw / w, th / h)
        nw, nh = int(w * scale + 0.5), int(h * scale + 0.5)
        im = im.resize((nw, nh), Image.LANCZOS)
        cx0 = (nw - tw) // 2
        focus = PHOTO_FOCUS.get(n, 0.42)
        cy0 = int((nh - th) * focus)
        cy0 = max(0, min(nh - th, cy0))
        photos[n] = im.crop((cx0, cy0, cx0 + tw, cy0 + th))
    return photos


PHOTOS = _load_photos()

# ---------------------------------------------------------------- icons
def draw_icon(d, kind, x, y, s=22, color=BLUE):
    """Draw a small pictogram in a s x s box at (x, y)."""
    if kind == "flame":
        d.polygon([(x + 11, y + 1), (x + 14, y + 7), (x + 18, y + 6),
                   (x + 20, y + 12), (x + 16, y + 20), (x + 6, y + 20),
                   (x + 2, y + 12), (x + 6, y + 8), (x + 8, y + 4)],
                  fill=RED)
    elif kind == "bars":
        for bx in (4, 10, 16):
            d.rectangle([x + bx, y + 3, x + bx + 2, y + 19], fill=color)
    elif kind == "missile":
        d.polygon([(x + 11, y + 1), (x + 14, y + 6), (x + 14, y + 13),
                   (x + 11, y + 20), (x + 8, y + 13), (x + 8, y + 6)],
                  fill=color)
        d.polygon([(x + 8, y + 13), (x + 3, y + 18), (x + 8, y + 16)],
                  fill=color)
        d.polygon([(x + 14, y + 13), (x + 19, y + 18), (x + 14, y + 16)],
                  fill=color)
    elif kind == "lectern":
        d.polygon([(x + 6, y + 20), (x + 16, y + 20), (x + 14, y + 9),
                   (x + 8, y + 9)], fill=color)
        d.line([x + 11, y + 9, x + 11, y + 4], fill=color, width=2)
        d.ellipse([x + 10, y + 2, x + 12, y + 4], fill=color)
    elif kind == "chart":
        d.line([x + 3, y + 19, x + 3, y + 4], fill=color, width=2)
        d.line([x + 3, y + 19, x + 19, y + 19], fill=color, width=2)
        d.line([x + 4, y + 6, x + 9, y + 10, x + 13, y + 8, x + 18, y + 15],
               fill=RED, width=2)
        d.polygon([(x + 18, y + 15), (x + 14, y + 14), (x + 18, y + 18)],
                  fill=RED)
    elif kind == "column":
        d.rectangle([x + 5, y + 3, x + 17, y + 5], fill=color)
        d.rectangle([x + 8, y + 5, x + 14, y + 18], fill=color)
        d.rectangle([x + 5, y + 18, x + 17, y + 21], fill=color)
    elif kind == "building":
        d.polygon([(x + 3, y + 10), (x + 11, y + 3), (x + 19, y + 10)],
                  fill=color)
        for bx in (5, 10, 15):
            d.rectangle([x + bx, y + 11, x + bx + 2, y + 18], fill=color)
        d.rectangle([x + 3, y + 18, x + 19, y + 21], fill=color)
    elif kind == "bitcoin":
        d.ellipse([x + 2, y + 2, x + 20, y + 20], outline=color, width=2)
        d.text((x + 11, y + 11), "B", font=F_B(14), fill=color,
               anchor="mm")
    elif kind == "island":
        d.ellipse([x + 3, y + 13, x + 19, y + 19], fill=color)
        d.line([x + 11, y + 13, x + 11, y + 5], fill=color, width=2)
        d.line([x + 11, y + 5, x + 6, y + 9], fill=color, width=2)
        d.line([x + 11, y + 5, x + 16, y + 9], fill=color, width=2)
        d.line([x + 11, y + 5, x + 11, y + 2], fill=color, width=2)
    elif kind == "paw":
        d.ellipse([x + 6, y + 10, x + 16, y + 20], fill=color)
        for ex, ey in ((5, 5), (11, 3), (17, 5)):
            d.ellipse([x + ex, y + ey, x + ex + 4, y + ey + 5],
                      fill=color)
    elif kind == "fin":
        d.polygon([(x + 4, y + 14), (x + 11, y + 3), (x + 16, y + 14)],
                  fill=color)
        d.line([x + 2, y + 16, x + 20, y + 16], fill=color, width=2)
        d.line([x + 4, y + 19, x + 18, y + 19], fill=color, width=1)
    elif kind == "flag":
        d.line([x + 5, y + 3, x + 5, y + 20], fill=color, width=2)
        d.rectangle([x + 5, y + 3, x + 19, y + 12], fill=color)
        d.rectangle([x + 8, y + 3, x + 11, y + 7], fill=(255, 255, 255))
        d.rectangle([x + 13, y + 8, x + 16, y + 12], fill=(255, 255, 255))
    elif kind == "pawn":
        d.ellipse([x + 8, y + 3, x + 14, y + 9], fill=color)
        d.polygon([(x + 11, y + 9), (x + 6, y + 18), (x + 16, y + 18)],
                  fill=color)
        d.rectangle([x + 4, y + 18, x + 18, y + 21], fill=color)


# ---------------------------------------------------------------- map
# Country-level map from Natural Earth 110m admin-0 countries
# (map_data/ne_110m_admin_0_countries.geojson). Land is coloured by
# region (continent, with a Middle East override), ocean is a
# contrasting blue, and country borders are drawn so a viewer can tell
# which country each pin sits in.
MAP_DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "map_data", "ne_110m_admin_0_countries.geojson")

OCEAN = (64, 116, 168)
REGION_FILL = {
    "North America": (140, 175, 205),
    "South America": (165, 195, 135),
    "Europe": (145, 185, 160),
    "Africa": (230, 200, 125),
    "Asia": (205, 180, 140),
    "Oceania": (175, 160, 205),
    "Antarctica": (215, 222, 228),
}
MIDDLE_EAST = {"SAU", "IRN", "IRQ", "ISR", "SYR", "JOR", "LBN", "TUR",
               "EGY", "YEM", "OMN", "ARE", "QAT", "KWT", "BHR", "CYP"}
MIDDLE_EAST_FILL = (222, 150, 105)
BORDER = (70, 70, 70)


def _load_countries():
    with open(MAP_DATA, encoding="utf-8") as fh:
        data = json.load(fh)
    countries = []
    for feat in data["features"]:
        props = feat["properties"]
        if props.get("CONTINENT") in ("Seven seas (open ocean)",
                                      "Antarctica"):
            continue
        a3 = props.get("ISO_A3") or props.get("ADM0_A3")
        if a3 in MIDDLE_EAST:
            fill = MIDDLE_EAST_FILL
        else:
            fill = REGION_FILL.get(props.get("CONTINENT"),
                                   (190, 190, 190))
        countries.append((feat["geometry"], fill))
    return countries


COUNTRIES = _load_countries()

# pin number -> (lon, lat, label dx, label dy)
PINS = {
    1: (46.7, 24.6, 0, -18),      # Riyadh
    2: (-16.6, 13.5, 0, 0),       # Banjul
    3: (80.3, 13.1, 14, 10),      # Chennai
    4: (-0.1, 51.5, 0, 18),      # London (BTC)
    5: (151.3, -33.9, 0, -18),    # Sydney / Bondi
    6: (35.2, 31.8, 0, 0),        # Jerusalem
    7: (-77, 39, -18, -4),        # Washington DC
    8: (-74, 40.7, 16, -12),      # New York (23h trading)
    9: (150.1, -36.2, 18, 0),     # Narooma
    10: (54.4, 24.5, 0, 18),      # Abu Dhabi
    11: (6.1, 46.2, 0, 0),        # Geneva
    12: (77.2, 28.6, -14, -14),   # New Delhi
    13: (138.6, -34.9, 0, 0),     # Adelaide (heatwave)
}

# ---------------------------------------------------------------- checks
def check_widths():
    """Print any text that would overflow its box. Returns warning count."""
    warns = 0

    def w(text, f):
        return f.getlength(text)

    for (n, region, icon, badge, headline, fact, why, src) in STORIES:
        if w(headline, F_B(27)) > 316:
            print("OVERFLOW headline #%d: %r = %.0fpx" %
                  (n, headline, w(headline, F_B(27))))
            warns += 1
        if w(fact, F_R(19)) > 316:
            print("OVERFLOW fact #%d: %r = %.0fpx" %
                  (n, fact, w(fact, F_R(19))))
            warns += 1
        if w(why, F_R(13)) > 316:
            print("OVERFLOW why #%d: %r = %.0fpx" %
                  (n, why, w(why, F_R(13))))
            warns += 1
        if w(src, F_R(11)) > 316:
            print("OVERFLOW source #%d: %r = %.0fpx" %
                  (n, src, w(src, F_R(11))))
            warns += 1
        chip = "SUN \u00b7 " + region
        chip_w = w(chip, F_B(13)) + 12
        badge_w = w(badge, F_B(11)) + 12
        row = 30 + chip_w + 4 + badge_w
        if row > 322:
            print("OVERFLOW chip row #%d: %.0fpx" % (n, row))
            warns += 1
    sub = ("Riyadh drones downed  \u00b7  Barrow leads in Gambia  "
           "\u00b7  BTC low $40,833, steadies $44,014  \u00b7  F1 decider "
           "tonight")
    if w(sub, F_R(15)) > 1000:
        print("OVERFLOW subhead: %.0fpx" % w(sub, F_R(15)))
        warns += 1
    for i, item in enumerate(ALSO_ON, 1):
        if w("\u2022 " + item, F_R(14)) > 494:
            print("OVERFLOW also-on #%d: %.0fpx" %
                  (i, w("\u2022 " + item, F_R(14))))
            warns += 1
    foot1 = ("DATE CHECK \u2014 EXCLUDED, NOT 6 DEC: Hasan executed "
             "\u00b7 F1 qualifying \u00b7 Mangione letter \u00b7 Reko Diq "
             "ends \u00b7 Lula surgery \u00b7 MI6 speech \u00b7 Hormuz "
             "tankers \u2014 all Dec 5")
    foot2 = ("Abby Choi \u00b7 BTC $51,575 \u00b7 Woolworths hack "
             "\u00b7 Sydney 41.7\u00b0C \u00b7 Papua riots \u00b7 "
             "Gonz\u00e1lez \u00b7 Netflix tax \u2014 all Dec 4  \u00b7  "
             "F-16 crash \u2014 Dec 4  \u00b7  Waltz press secretary "
             "\u2014 Dec 4")
    foot3 = ("CONFIRMED \u2014 two sources   \u00b7    OFFICIAL \u2014 "
             "official statement    \u00b7    CLAIM \u2014 one side\u2019s "
             "claim    \u00b7    TODAY \u2014 scheduled for tonight"
             "    \u00b7    SUSPECTED \u2014 cause unconfirmed")
    for j, line in enumerate((foot1, foot2, foot3), 1):
        if w(line, F_R(13)) > 1000:
            print("OVERFLOW footer line %d: %.0fpx" % (j, w(line, F_R(13))))
            warns += 1
    print("width check: %d warnings" % warns)
    return warns


# ---------------------------------------------------------------- draw
def draw_masthead(d):
    d.rectangle([0, 0, W, 88], fill=BLUE)
    d.text((W // 2, 8), "THE WORLD IN ONE DAY", font=F_SERIF_B(40),
           fill=(255, 255, 255), anchor="ma")
    d.text((W // 2, 50), "SUNDAY, 6 DECEMBER 2026", font=F_B(20),
           fill=(255, 255, 255), anchor="ma")
    d.text((W // 2, 72),
           "Riyadh drones downed  \u00b7  Barrow leads in Gambia  "
           "\u00b7  BTC low $40,833, steadies $44,014  \u00b7  F1 decider "
           "tonight",
           font=F_R(15), fill=(200, 210, 230), anchor="ma")


def draw_numbers(d):
    d.rectangle([0, 88, W, 130], fill=STRIP_BG)
    d.line([0, 88, W, 88], fill=CELL_BORDER, width=1)
    d.line([0, 130, W, 130], fill=CELL_BORDER, width=1)
    col_w = W // 6
    for i, (value, label) in enumerate(NUMBERS):
        cx = col_w * i + col_w // 2
        d.text((cx, 92), value, font=F_B(24), fill=BLUE, anchor="ma")
        d.text((cx, 116), label, font=F_B(11), fill=INK, anchor="ma")
        if i:
            d.line([col_w * i, 94, col_w * i, 124], fill=CELL_BORDER,
                   width=1)


def draw_cell(img, d, story):
    n, region, icon, badge, headline, fact, why, src = story
    col = (n - 1) % 3
    row = (n - 1) // 3
    cx = 12 + col * 336
    cy = 130 + row * 136
    d.rectangle([cx, cy, cx + 328, cy + 136], fill=CELL_BG,
                outline=CELL_BORDER, width=1)
    # picture band across the top of the cell
    photo = PHOTOS.get(n)
    if photo is not None:
        img.paste(photo, (cx + 1, cy + 1))
    else:
        d.rectangle([cx + 1, cy + 1, cx + 327, cy + 54], fill=ICON_BG)
        draw_icon(d, icon, cx + 150, cy + 16)
    # number circle, overlaid on the photo with a white ring
    d.ellipse([cx + 3, cy + 3, cx + 25, cy + 25], fill=BLUE,
              outline=(255, 255, 255), width=2)
    d.text((cx + 14, cy + 14), str(n), font=F_B(14),
           fill=(255, 255, 255), anchor="mm")
    # date chip, overlaid on the photo
    chip = "SUN \u00b7 " + region
    chip_w = F_B(13).getlength(chip) + 12
    d.rectangle([cx + 30, cy + 3, cx + 30 + chip_w, cy + 23], fill=RED)
    d.text((cx + 36, cy + 13), chip, font=F_B(13),
           fill=(255, 255, 255), anchor="lm")
    # badge pill, right aligned, overlaid on the photo
    bc = BADGE_STYLE[badge]
    bw = F_B(11).getlength(badge) + 12
    bx1 = cx + 328 - 6
    bx0 = bx1 - bw
    d.rounded_rectangle([bx0, cy + 3, bx1, cy + 23], radius=10,
                        fill=(255, 255, 255), outline=bc, width=1)
    d.text(((bx0 + bx1) // 2, cy + 13), badge, font=F_B(11), fill=bc,
           anchor="mm")
    # headline, fact, why, source
    d.text((cx + 6, cy + 57), headline, font=F_B(27), fill=INK)
    d.text((cx + 6, cy + 86), fact, font=F_R(19), fill=INK)
    d.text((cx + 6, cy + 107), "WHY:", font=F_B(13), fill=BLUE2)
    why_rest = why[4:]
    d.text((cx + 6 + F_B(13).getlength("WHY:"), cy + 107), why_rest,
           font=F_R(13), fill=(68, 68, 68))
    d.text((cx + 6, cy + 121), src, font=F_R(11), fill=GRAY)


def draw_tonight(d):
    # Fill the two empty slots in the last grid row (row 5, cols 2-3).
    x, y, w, h = 348, 674, 664, 136
    d.rectangle([x, y, x + w, y + h], fill=MAP_BG, outline=BLUE, width=1)
    d.text((x + 10, y + 10), "STILL TO COME TONIGHT", font=F_B(17),
           fill=BLUE)
    d.text((x + 10, y + 38),
           "F1 Abu Dhabi GP, 21:00 CST \u2014 Russell 282, Norris 274",
           font=F_R(15), fill=INK)
    d.text((x + 10, y + 62),
           "Chess Game 10 vs Sindarov, 22:00 CST \u2014 Gukesh must win, "
           "trails 5.5\u20133.5",
           font=F_R(15), fill=INK)
    d.text((x + 10, y + 86),
           "SMAT final 19:00 \u00b7 PL derbies 22:00 / 00:30 \u00b7 "
           "Gambia results",
           font=F_R(15), fill=INK)
    d.text((x + 10, y + 110),
           "Eisenkot announcement also tonight. Outcomes unknown "
           "at press time.",
           font=F_R(13), fill=GRAY)


def draw_map(d):
    d.text((12, 814), "WHERE IT HAPPENED \u2014 13 STORIES PINNED",
           font=F_B(16), fill=BLUE)
    mx0, my0, mx1, my1 = 12, 832, 1012, 908
    d.rectangle([mx0, my0, mx1, my1], fill=OCEAN)

    def px(lon):
        return mx0 + (lon + 180.0) / 360.0 * (mx1 - mx0)

    def py(lat):
        return my1 - (lat + 40.0) / 118.0 * (my1 - my0)

    # graticule, over the ocean, under the land
    for lon in range(-150, 180, 30):
        d.line([px(lon), my0, px(lon), my1], fill=(110, 155, 195),
               width=1)
    for lat in (-30, 0, 30, 60):
        d.line([mx0, py(lat), mx1, py(lat)], fill=(110, 155, 195),
               width=1)
    # countries, coloured by region, with borders
    for geom, fill in COUNTRIES:
        if geom["type"] == "Polygon":
            polys = [geom["coordinates"]]
        elif geom["type"] == "MultiPolygon":
            polys = geom["coordinates"]
        else:
            continue
        for poly in polys:
            ring = poly[0]
            pts = [(px(lon), py(lat)) for lon, lat in ring]
            d.polygon(pts, fill=fill, outline=BORDER)
    # pins
    for n in sorted(PINS):
        lon, lat, dx, dy = PINS[n]
        x, y = px(lon), py(lat)
        d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=RED)
        lx, ly = x + dx, y + dy
        if dx or dy:
            d.line([x, y, lx, ly], fill=RED, width=1)
        d.ellipse([lx - 11, ly - 11, lx + 11, ly + 11], fill=RED,
                  outline=(255, 255, 255), width=1)
        d.text((lx, ly), str(n), font=F_B(13), fill=(255, 255, 255),
               anchor="mm")
    d.rectangle([mx0, my0, mx1, my1], outline=CELL_BORDER, width=1)


def draw_also_on(d):
    d.text((12, 912), "ALSO ON SUNDAY 6 DECEMBER \u00b7 8 MORE",
           font=F_B(17), fill=BLUE)
    for i, item in enumerate(ALSO_ON):
        col = i % 2
        row = i // 2
        x = 12 + col * 506
        y = 930 + row * 13
        d.text((x, y), "\u2022 " + item, font=F_R(14), fill=INK)


def draw_footer(d):
    d.line([0, 984, W, 984], fill=CELL_BORDER, width=1)
    d.text((12, 986),
           "DATE CHECK \u2014 EXCLUDED, NOT 6 DEC: Hasan executed "
           "\u00b7 F1 qualifying \u00b7 Mangione letter \u00b7 Reko Diq "
           "ends \u00b7 Lula surgery \u00b7 MI6 speech \u00b7 Hormuz "
           "tankers \u2014 all Dec 5",
           font=F_R(13), fill=INK)
    d.text((12, 998),
           "Abby Choi \u00b7 BTC $51,575 \u00b7 Woolworths hack "
           "\u00b7 Sydney 41.7\u00b0C \u00b7 Papua riots \u00b7 "
           "Gonz\u00e1lez \u00b7 Netflix tax \u2014 all Dec 4  \u00b7  "
           "F-16 crash \u2014 Dec 4  \u00b7  Waltz press secretary "
           "\u2014 Dec 4",
           font=F_R(13), fill=INK)
    d.text((12, 1010),
           "CONFIRMED \u2014 two sources   \u00b7    OFFICIAL \u2014 "
           "official statement    \u00b7    CLAIM \u2014 one side\u2019s "
           "claim    \u00b7    TODAY \u2014 scheduled for tonight"
           "    \u00b7    SUSPECTED \u2014 cause unconfirmed",
           font=F_R(13), fill=GRAY)


def main():
    check_widths()
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    draw_masthead(d)
    draw_numbers(d)
    for story in STORIES:
        draw_cell(img, d, story)
    draw_tonight(d)
    draw_map(d)
    draw_also_on(d)
    draw_footer(d)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "entry.png")
    img.save(out, "PNG")
    print("saved", out, img.size)


if __name__ == "__main__":
    main()
