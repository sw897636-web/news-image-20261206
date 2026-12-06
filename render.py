#!/usr/bin/env python3
"""Render the Sunday 6 December 2026 world-news image (1024x1024).

Rebuilt from the finished picture itself: every constant below was measured
off entry.png with PIL (pixel colours, ink boxes, grid geometry) and every
line of text was read off the picture and checked against the research file.
Run:  python3 render.py   ->  writes entry.png next to this file.
"""
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent

# ---------------------------------------------------------------- colours
CREAM = (247, 243, 232)      # page background
NAVY = (20, 38, 76)          # masthead, numbers, tonight border
RED = (158, 27, 27)          # tags, pins, TODAY badge
TAN = (237, 230, 211)        # numbers-bar background
DIVIDER = (201, 194, 178)    # cell borders, numbers dividers, map border
INK = (26, 26, 26)           # body text
GREY = (128, 128, 128)       # source lines
BLUE = (29, 78, 158)         # WHY prefix, OFFICIAL badge
GREEN = (30, 122, 52)        # CONFIRMED badge
AMBER = (154, 106, 0)        # SUSPECTED badge
SUBTLE = (200, 210, 230)     # masthead subtitle on navy
WHITE = (255, 255, 255)
TONIGHT_BG = (233, 237, 240)
TONIGHT_DIM = (110, 110, 110)
LEGEND_GREY = (120, 120, 120)
OCEAN = (64, 116, 168)
GRIDLINE = (110, 155, 195)
OUTLINE = (70, 70, 70)       # country outlines on the map

# land fills, one per region
LAND = {
    "North America": (140, 175, 205),
    "South America": (165, 195, 135),
    "Africa": (230, 200, 125),
    "Europe": (145, 185, 160),
    "Asia": (205, 180, 140),
    "Middle East": (222, 150, 105),
    "Oceania": (175, 160, 205),
}

# ---------------------------------------------------------------- fonts
SYS = Path("/usr/share/fonts/truetype/dejavu")
COND = Path("/home/hatch/workspace/makefun/news-image-20261122-review"
            "/dejavu-fonts-ttf-2.37/ttf")


def font(name, size):
    table = {
        "sans": SYS / "DejaVuSans.ttf",
        "sansB": SYS / "DejaVuSans-Bold.ttf",
        "sansC": COND / "DejaVuSansCondensed.ttf",
        "sansCB": COND / "DejaVuSansCondensed-Bold.ttf",
        "serifB": SYS / "DejaVuSerif-Bold.ttf",
        "serifCB": COND / "DejaVuSerifCondensed-Bold.ttf",
    }
    return ImageFont.truetype(str(table[name]), size)


# ---------------------------------------------------------------- content
MASTHEAD_TITLE = "THE WORLD IN ONE DAY"
MASTHEAD_DATE = "SUNDAY, 6 DECEMBER 2026"
MASTHEAD_SUB = ("Riyadh drones downed \u00b7 Barrow leads in Gambia \u00b7 "
                "BTC low $40,833, steadies $44,014 \u00b7 F1 decider tonight")

NUMBERS = [
    ("2", "DRONES DOWNED \u00b7 RIYADH"),
    ("49.04%", "BARROW \u00b7 GAMBIA COUNT"),
    ("$40,833", "BITCOIN OVERNIGHT LOW"),
    ("23", "HOURS/DAY \u00b7 US TRADING"),
    ("16", "BONDI DEATHS (AFP)"),
    ("5.5\u20133.5", "SINDAROV-GUKESH"),
]

BADGE_COLOUR = {"CONFIRMED": GREEN, "OFFICIAL": BLUE,
                "SUSPECTED": AMBER, "TODAY": RED}

# tag, badge, title, subtitle, why, source, photo
CELLS = [
    ("SUN \u00b7 SAUDI ARABIA", "OFFICIAL", "Riyadh drones downed",
     "Coalition downs 2 Houthi drones",
     "Red Sea war now aims at the capital",
     "Coalition statement + Arab News, Sun Dec 6", "01.jpg"),
    ("SUN \u00b7 THE GAMBIA", "OFFICIAL", "Barrow leads count",
     "Barrow 49.04%, 18.87% counted",
     "Incumbent ahead, short of a majority",
     "Partial count, 03:00 GMT Sun Dec 6", "02.jpg"),
    ("SUN \u00b7 INDIA", "CONFIRMED", "Man-eater spotted",
     "Tiger T37 in Chennai rescue centre",
     "Sighted in rescue centre, not yet caught",
     "Times of India + Mathrubhumi, Sun Dec 6", "03.jpg"),
    ("SUN \u00b7 MARKETS", "CONFIRMED", "BTC steadies $44,014",
     "Low $40,833, steadies $44,014",
     "Bounced off the overnight low",
     "Finnhub/Binance snapshot, 05:31 UTC Sun", "04.jpg"),
    ("SUN \u00b7 AUSTRALIA", "CONFIRMED", "Bondi: 16 dead",
     "Albanese: \u201cmore needs to be done\u201d",
     "PM speaks as antisemitism fight continues",
     "AFP + Straits Times, Sun Dec 6", "05.jpg"),
    ("SUN \u00b7 ISRAEL", "CONFIRMED", "Eisenkot deadline",
     "Mandate expires tonight, 61 needed",
     "Tonight: a government, or the mandate ends",
     "Al Jazeera + Haaretz, Sun Dec 6", "06.jpg"),
    ("SUN \u00b7 USA", "CONFIRMED", "Dems curb Iran funds",
     "Shutdown leverage on Iran funding",
     "Power of the purse to stop a war",
     "AP via TVNZ + Firstpost, 04:46 UTC Sun", "07.jpg"),
    ("SUN \u00b7 MARKETS", "CONFIRMED", "US exchanges go 23h",
     "23h/day, 1h pause 20:00\u201321:00 ET",
     "Biggest US market-hours change in years",
     "Fast Company (Dec 4) + Nasdaq \u00b7 In effect Sun Dec 6", "08.jpg"),
    ("SUN \u00b7 AUSTRALIA", "SUSPECTED", "Suspected shark death",
     "Man in his 20s killed at Narooma",
     "Fatal surf on an unpatrolled beach",
     "Xinhua + AFP, Sun Dec 6", "09.jpg"),
    ("SUN \u00b7 UAE", "TODAY", "F1 decider tonight",
     "Tonight \u2014 Russell 282, Norris 274",
     "Title decided in the desert tonight",
     "formula1.com + FIA, race Sun Dec 6", "10.jpg"),
    ("SUN \u00b7 SWITZERLAND", "TODAY", "Gukesh must win",
     "Game 10 vs Sindarov, trails 5.5\u20133.5",
     "Must beat Sindarov tonight to keep title alive",
     "chess.com + Sportstar, Sun Dec 6", "11.jpg"),
    ("SUN \u00b7 INDIA", "CONFIRMED", "States to ratify quota",
     "7 states set to ratify; Bihar first",
     "Women\u2019s quota moves to the states",
     "Times Now + Moneycontrol, Sun Dec 6", "12.jpg"),
    ("SUN \u00b7 AUSTRALIA", "CONFIRMED", "Heatwave to top 40\u00b0C",
     "Fire bans in 9 South Australian areas",
     "Fire bans across South Australia + Victoria",
     "ABC + SMH, Sun Dec 6", "13.jpg"),
]

TONIGHT_TITLE = "STILL TO COME TONIGHT"
TONIGHT_LINES = [
    "F1 Abu Dhabi GP, 21:00 CST \u2014 Russell 282, Norris 274",
    "Chess Game 10 vs Sindarov, 22:00 CST \u2014 Gukesh must win, trails 5.5\u20133.5",
    "Cricket (SMAT) final 19:00 \u00b7 PL derbies 22:00 / 00:30 \u00b7 Gambia results",
    "Eisenkot announcement also tonight. Outcomes unknown at press time.",
]

MAP_TITLE = "WHERE IT HAPPENED \u2014 13 STORIES PINNED"

ALSO_TITLE = "ALSO ON SUNDAY 6 DECEMBER \u00b7 4 MORE"
ALSO_LEFT = [
    "\u2022 Bellarine boat capsize kills 2; Aus Open golf final under way",
    "\u2022 Meninga drink-driving charge (0.081); SMAT final tonight",
]
ALSO_RIGHT = [
    "\u2022 PL derbies tonight; OpenAI, Anthropic flag AI encryption flaws",
    "\u2022 Gambia results tonight; Bondi concert, 15,000 expected",
]

DC_TITLE = "DATE CHECK \u2014 EXCLUDED, NOT 6 DEC"
DC_LINES = [
    "Dec 5 (7): Hasan execution, F1 qualifying, Mangione letter, Reko Diq, "
    "Lula surgery, MI6 speech, Hormuz tankers.",
    "Dec 4 (9): Abby Choi, BTC $51,575, Woolworths hack, Sydney 41.7\u00b0C, "
    "Papua riots, Gonz\u00e1lez, Netflix tax, F-16 crash, Waltz press secretary.",
]
LEGEND = ("CONFIRMED \u2014 two sources \u00b7 OFFICIAL \u2014 official statement "
          "\u00b7 CLAIM \u2014 one side\u2019s claim \u00b7 TODAY \u2014 scheduled "
          "for tonight \u00b7 SUSPECTED \u2014 cause unconfirmed")

# map pins: (lon, lat, circle centre x, circle centre y). The dot sits on the
# true lon/lat; the numbered circle is offset where pins would collide.
# Centres measured off the finished picture (red-disc bounding boxes).
PINS = [
    (46.7, 24.6, 641, 842),    # 1 Riyadh
    (-16.6, 13.45, 465, 863),  # 2 Banjul
    (80.3, 13.1, 749, 873),    # 3 Chennai
    (-0.1, 51.5, 511, 863),    # 4 London / BTC
    (151.2, -33.9, 921, 858),  # 5 Bondi
    (35.2, 31.8, 609, 854),    # 6 Israel
    (-77.0, 38.9, 280, 847),   # 7 Washington DC
    (-74.0, 40.7, 322, 841),   # 8 New York
    (150.1, -36.2, 958, 878),  # 9 Narooma
    (54.4, 24.5, 663, 876),    # 10 Abu Dhabi
    (6.1, 46.2, 528, 847),     # 11 Geneva
    (77.2, 28.6, 712, 843),    # 12 Delhi
    (138.6, -34.9, 869, 875),  # 13 Adelaide
]

# photo strips: each photo is resized to 326 wide (Lanczos) and a 53px
# vertical slice is taken; the slice offset below is per photo, measured
# off the finished picture (the slice that shows the subject).
PHOTO_Y0 = [54, 72, 82, 141, 52, 68, 50, 69, 95, 80, 82, 68, 81]


def photo_strip(photo):
    """The 326x53 strip of one photo, as it appears in its cell."""
    pic = Image.open(HERE / "photos" / photo).convert("RGB")
    w, h = pic.size
    resized = pic.resize((PHOTO_W, round(h * PHOTO_W / w)), Image.LANCZOS)
    y0 = PHOTO_Y0[int(photo[:2]) - 1]
    return resized.crop((0, y0, PHOTO_W, y0 + PHOTO_H))


# ---------------------------------------------------------------- geometry
COLS = [(12, 340), (348, 676), (684, 1012)]
ROWS = [130, 266, 402, 538, 674]
ROW_H = 136
PHOTO_W, PHOTO_H = 326, 53

MAP_X0, MAP_Y0, MAP_X1, MAP_Y1 = 12, 832, 1012, 890


def project(lon, lat):
    """Equirectangular: lon -180..180 -> x 12..1012, lat 0 at y 870."""
    return (512 + lon * 1000 / 360.0, 870 - lat * 0.5)


def region_of(props):
    """Map fill colour for one country, from its Natural Earth fields."""
    if props.get("SUBREGION") == "Western Asia" or props.get("NAME") == "Egypt":
        return LAND["Middle East"]
    return LAND.get(props.get("CONTINENT"), LAND["Oceania"])


def split_ring(ring):
    """Cut a lon/lat ring wherever it jumps across the antimeridian."""
    parts, cur = [], [ring[0]]
    for a, b in zip(ring, ring[1:]):
        if abs(b[0] - a[0]) > 180:
            parts.append(cur)
            cur = [b]
        else:
            cur.append(b)
    parts.append(cur)
    return parts


# ---------------------------------------------------------------- text help
_ink_cache = {}


def _ink_box(s, fnt):
    """Actual ink box of a string in this font, as (dx, dy, w, h).

    dx/dy is where the ink starts relative to the draw position; w/h is
    the ink size. Measured by rendering once on a scratch mask, because
    font.getbbox() counts side bearings the ink never touches.
    """
    key = (s, fnt)
    got = _ink_cache.get(key)
    if got is None:
        w = int(fnt.getlength(s)) + 8
        h = int(fnt.size * 2) + 8
        mask = Image.new("L", (w, h), 0)
        md = ImageDraw.Draw(mask)
        md.text((4, 4), s, font=fnt, fill=255)
        box = mask.getbbox()
        got = (box[0] - 4, box[1] - 4, box[2] - box[0], box[3] - box[1])
        _ink_cache[key] = got
    return got


def text_cx_draw(draw, s, fnt, fill, cx, draw_y):
    """Draw s centred on cx by advance width, top edge at draw_y.

    This is how the numbers bar is laid out: every value shares one
    draw_y, so glyphs with different ink tops (like "49.04%" vs
    "$40,833") land where the original put them instead of being
    forced onto one ink top.
    """
    x = cx - fnt.getlength(s) / 2.0
    draw.text((x, draw_y), s, font=fnt, fill=fill)


def text(draw, s, fnt, fill, ink_left=None, ink_top=None, center_x=None):
    """Draw text placed by its actual ink box (not the font's em box).

    Give ink_top plus either ink_left or center_x. The ink box is measured
    from a real render, so the same call lands the same pixels every time.
    """
    dx, dy, ink_w, _ink_h = _ink_box(s, fnt)
    if center_x is not None:
        x = center_x - (ink_w - 1) // 2 - dx
    else:
        x = ink_left - dx
    y = ink_top - dy
    draw.text((x, y), s, font=fnt, fill=fill)
    return ink_w


def width_check(draw, items):
    """Warn about any line wider than the space it has to fit in."""
    bad = 0
    for label, s, fnt, limit in items:
        w = fnt.getlength(s)
        if w > limit:
            print(f"WIDTH WARNING: {label} is {w:.0f}px, limit {limit}px")
            bad += 1
    return bad


# ---------------------------------------------------------------- build
def build():
    img = Image.new("RGB", (1024, 1024), CREAM)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.rectangle([0, 0, 1023, 87], fill=NAVY)
    text(d, MASTHEAD_TITLE, font("serifCB", 40), WHITE,
         ink_top=16, center_x=512)
    text(d, MASTHEAD_DATE, font("sansCB", 20), WHITE,
         ink_top=54, center_x=512)
    text(d, MASTHEAD_SUB, font("sans", 14), SUBTLE,
         ink_top=74, center_x=512)

    # ---- numbers bar ----
    d.rectangle([0, 88, 1023, 129], fill=TAN)
    for x in (170, 340, 510, 680, 850):
        d.line([(x, 94), (x, 124)], fill=DIVIDER, width=1)
    for i, (value, label) in enumerate(NUMBERS):
        cx = 85 + i * 170
        text_cx_draw(d, value, font("sansCB", 24), NAVY, cx, 92)
        text_cx_draw(d, label, font("sansC", 12), INK, cx, 115)

    # ---- story grid ----
    f_title = font("sansCB", 27)
    f_sub = font("sansC", 18.8)
    f_why = font("sansC", 12.8)
    f_why_b = font("sansCB", 12.8)
    f_src = font("sansC", 10.9)
    f_tag = font("sansB", 12)
    f_badge = font("sansCB", 10)
    f_digit = font("sansB", 11)
    for idx, cell in enumerate(CELLS):
        tag, badge, title, sub, why, src, photo = cell
        r, c = divmod(idx, 3)
        x0, x1 = COLS[c]
        y0 = ROWS[r]
        d.rectangle([x0, y0, x1, y0 + ROW_H], fill=WHITE)
        img.paste(photo_strip(photo), (x0 + 1, y0 + 1))
        d.rectangle([x0, y0, x1, y0 + ROW_H], outline=DIVIDER, width=1)
        # number circle, top-left of the photo
        cx, cy = x0 + 14, y0 + 14
        d.ellipse([cx - 11, cy - 11, cx + 11, cy + 11], fill=WHITE)
        d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=NAVY)
        text(d, str(idx + 1), f_digit, WHITE, ink_top=cy - 5, center_x=cx)
        # red tag, right of the number circle
        tag_w = int(f_tag.getlength(tag)) + 14
        tx0, tx1 = x0 + 30, x0 + 30 + tag_w
        d.rectangle([tx0, y0 + 3, tx1, y0 + 23], fill=RED)
        text(d, tag, f_tag, WHITE, ink_top=y0 + 9,
             center_x=(tx0 + tx1) // 2)
        # badge pill, top-right of the photo
        bcol = BADGE_COLOUR[badge]
        badge_w = int(f_badge.getlength(badge)) + 24
        bx1 = x1 - 1
        bx0 = bx1 - badge_w
        d.rounded_rectangle([bx0, y0 + 3, bx1, y0 + 23], radius=10,
                            fill=WHITE, outline=bcol, width=1)
        text(d, badge, f_badge, bcol, ink_top=y0 + 9,
             center_x=(bx0 + bx1) // 2)
        # body lines
        text(d, title, f_title, INK, ink_left=x0 + 8, ink_top=y0 + 62)
        text(d, sub, f_sub, INK, ink_left=x0 + 8, ink_top=y0 + 89)
        text(d, "WHY: ", f_why_b, BLUE, ink_left=x0 + 8, ink_top=y0 + 110)
        why_x = x0 + 8 + int(f_why_b.getlength("WHY: "))
        text(d, why, f_why, INK, ink_left=why_x, ink_top=y0 + 110)
        text(d, src, f_src, GREY, ink_left=x0 + 8, ink_top=y0 + 123)

    # ---- still to come tonight (row 5, columns 2-3) ----
    tx0, tx1, ty0, ty1 = 348, 1012, 674, 810
    d.rectangle([tx0, ty0, tx1, ty1], fill=TONIGHT_BG, outline=NAVY, width=1)
    text(d, TONIGHT_TITLE, font("sansCB", 17), NAVY,
         ink_left=tx0 + 11, ink_top=687)
    f_tonight = font("sansC", 15)
    f_tonight_dim = font("sansC", 13)
    for i, line in enumerate(TONIGHT_LINES):
        if i == 3:
            text(d, line, f_tonight_dim, TONIGHT_DIM,
                 ink_left=tx0 + 12, ink_top=787)
        else:
            text(d, line, f_tonight, INK,
                 ink_left=tx0 + 12, ink_top=714 + i * 24)

    # ---- map ----
    text(d, MAP_TITLE, font("sans", 16), NAVY, ink_left=12, ink_top=817)
    # The sea, the land and the graticule live on their own layer, clipped
    # to the frame plus one pixel top and bottom: the land pokes a pixel
    # past the border at the top and bottom (northern Canada, Patagonia),
    # but Antarctica must not show, so the layer stops at y 831..891.
    mimg = Image.new("RGB", (1001, 61), CREAM)
    m = ImageDraw.Draw(mimg)
    OX, OY = -12, -831  # main-image coords -> layer coords

    def mproj(lon, lat):
        x, y = project(lon, lat)
        return (x + OX, y + OY)

    m.rectangle([MAP_X0 + OX, MAP_Y0 + OY, MAP_X1 + OX, MAP_Y1 + OY],
                fill=OCEAN)
    # The graticule sits under the land: over the sea it shows, over the
    # continents the land covers it.
    for lon in range(-150, 151, 30):
        x = 512 + lon * 1000 / 360.0
        m.line([(x + OX, MAP_Y0 + OY), (x + OX, MAP_Y1 + OY)],
               fill=GRIDLINE, width=1)
    for lat in (60, 30, 0, -30):
        y = 870 - lat * 0.5
        m.line([(MAP_X0 + OX, y + OY), (MAP_X1 + OX, y + OY)],
               fill=GRIDLINE, width=1)
    geo = json.loads((HERE / "map_data"
                      / "ne_110m_admin_0_countries.geojson").read_text())
    for feat in geo["features"]:
        fill = region_of(feat["properties"])
        geom = feat["geometry"]
        polys = []
        if geom["type"] == "Polygon":
            polys = [geom["coordinates"]]
        elif geom["type"] == "MultiPolygon":
            polys = geom["coordinates"]
        for poly in polys:
            for ring in poly:
                for part in split_ring(ring):
                    xy = [mproj(lon, lat) for lon, lat in part]
                    m.polygon(xy, fill=fill, outline=OUTLINE)
    img.paste(mimg, (12, 831))
    f_pin = font("sansB", 11)
    for i, (lon, lat, cx, cy) in enumerate(PINS):
        px_, py_ = project(lon, lat)
        dx, dy = int(round(px_)), int(round(py_))
        if (cx, cy) != (dx, dy):
            d.line([(cx, cy), (dx, dy)], fill=RED, width=1)
        d.ellipse([px_ - 4, py_ - 4, px_ + 4, py_ + 4], fill=RED)
        d.ellipse([cx - 11, cy - 11, cx + 11, cy + 11], fill=WHITE)
        d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=RED)
        text(d, str(i + 1), f_pin, WHITE, ink_top=cy - 5, center_x=cx)
    d.rectangle([MAP_X0, MAP_Y0, MAP_X1, MAP_Y1], outline=DIVIDER, width=1)

    # ---- footer ----
    text(d, ALSO_TITLE, font("sansB", 15.3), NAVY, ink_left=12, ink_top=897)
    f_also = font("sans", 15.1)
    for i, line in enumerate(ALSO_LEFT):
        text(d, line, f_also, NAVY, ink_left=12, ink_top=916 + i * 22)
    for i, line in enumerate(ALSO_RIGHT):
        text(d, line, f_also, NAVY, ink_left=520, ink_top=916 + i * 22)
    d.line([(12, 958), (1012, 958)], fill=DIVIDER, width=1)
    text(d, DC_TITLE, font("sansCB", 15), NAVY, ink_left=13, ink_top=962)
    f_dc = font("sansC", 15)
    for i, line in enumerate(DC_LINES):
        text(d, line, f_dc, INK, ink_left=13, ink_top=978 + i * 16)
    text(d, LEGEND, font("sans", 12.8), LEGEND_GREY,
         ink_left=12, ink_top=1011)

    # ---- width self-check ----
    problems = width_check(d, [
        ("masthead subtitle", MASTHEAD_SUB, font("sans", 14), 1000),
        ("tonight L1", TONIGHT_LINES[0], font("sansC", 15), 660),
        ("tonight L2", TONIGHT_LINES[1], font("sansC", 15), 660),
        ("tonight L3", TONIGHT_LINES[2], font("sansC", 15), 660),
        ("tonight L4", TONIGHT_LINES[3], font("sansC", 15), 660),
        ("also left 1", ALSO_LEFT[0], font("sans", 15), 500),
        ("also left 2", ALSO_LEFT[1], font("sans", 15), 500),
        ("also right 1", ALSO_RIGHT[0], font("sans", 15), 490),
        ("also right 2", ALSO_RIGHT[1], font("sans", 15), 490),
        ("dc line 1", DC_LINES[0], font("sansC", 15), 1000),
        ("dc line 2", DC_LINES[1], font("sansC", 15), 1000),
        ("legend", LEGEND, font("sans", 12.8), 1000),
    ] + [
        (f"cell {i + 1} title", cell[2], f_title, 319)
        for i, cell in enumerate(CELLS)
    ] + [
        (f"cell {i + 1} subtitle", cell[3], f_sub, 319)
        for i, cell in enumerate(CELLS)
    ] + [
        (f"cell {i + 1} why", "WHY: " + cell[4], f_why, 319)
        for i, cell in enumerate(CELLS)
    ] + [
        (f"cell {i + 1} source", cell[5], f_src, 319)
        for i, cell in enumerate(CELLS)
    ])
    print(f"width check: {problems} warnings")

    out = HERE / "entry.png"
    img.save(out)
    print(f"wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    build()
