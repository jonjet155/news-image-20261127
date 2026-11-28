#!/usr/bin/env python3
"""news-image-20261127 v6 — Friday 27 November 2026: The World in One Day.
Code-drawn flat 2D vector front page, 1024x1024. Written fresh for v6 from
the competition brief and the verified 27-Nov story set. No photo, no copied
art. All news verified from live wires (Reuters/AP/BBC/Al Jazeera/Xinhua/
RNZ/ISU/FAO/WFP) for 27 Nov 2026. v6 changes vs v5: the horizontal big-number
strip is replaced by a navy THE DAY IN NUMBERS sidebar; every hero art
carries a data chip; WHY IT MATTERS under each hero deck; veracity chips
move onto the kicker line; heroes reselected to the three biggest verified
numbers of the day (NZ final count, CSI 300 +4.2%, Pacific Archer).
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

CREAM = (251, 243, 228)
PAPER = (255, 251, 240)
INK = (30, 27, 22)
MUTED = (90, 82, 70)
CORAL = (212, 61, 42)
MUSTARD = (214, 158, 44)
TEAL = (42, 122, 110)
NAVY = (38, 64, 110)
SKY = (168, 205, 222)
SEA = (126, 178, 205)
LAND = (168, 196, 130)
LAND2 = (146, 182, 112)
RULE = (30, 27, 22)
LIGHT = (238, 226, 205)
BAND = (243, 232, 210)
GOLD = (232, 184, 84)
AMBER = (200, 110, 30)

FD = "/usr/share/fonts/truetype/dejavu/"

def F(name, size):
    return ImageFont.truetype(FD + name, size)

SERIF_B = lambda s: F("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: F("DejaVuSerif.ttf", s)
SERIF_I = lambda s: F("DejaVuSerif-Italic.ttf", s)
SANS_B = lambda s: F("DejaVuSans-Bold.ttf", s)
SANS = lambda s: F("DejaVuSans.ttf", s)

# ---------------------------------------------------------------- data
# tag: O=OFFICIAL C=CONFIRMED R=REPORTED L=CLAIM F=FORECAST
# Panels 1-13 (heroes 1-3). Headlines in caps by hand (no case transform).
PANELS = [
 dict(n=1, tag="O", region="Oceania", lon=166.8, lat=-41.3, scene="parliament",
      kick="WELLINGTON · ELECTION", chip="65 OF 130",
      head="FINAL COUNT: LUXON A SEAT SHORT",
      deck="National, ACT and NZ First hold 65 of 130 seats; the Opportunity Party's 7 MPs decide.",
      why="Another vote is possible.",
      src="Electoral Commission · RNZ · BBC"),
 dict(n=2, tag="O", region="Asia", lon=121.5, lat=31.2, scene="market",
      kick="SHANGHAI · MARKETS", chip="CSI 300 +4.2%",
      head="CHINA SHARES SOAR ON BEIJING PLEDGE",
      deck="A State Council pledge lifts the CSI 300 4.2%, its best day since October 2024.",
      why="Beijing backs its market.",
      src="State Council via Xinhua · CNBC"),
 dict(n=3, tag="O", region="Middle East", lon=56.3, lat=26.5, scene="ship",
      kick="GULF OF OMAN · IRAN WAR", chip="SHIP DISABLED",
      head="US SAYS IT DISABLED A BLOCKADE RUNNER",
      deck="A strike hit the stern of the Pacific Archer; its crew is unharmed.",
      why="Sixth ship disabled since July.",
      src="US Central Command · AP · DW"),
 dict(n=4, tag="O", region="Europe", lon=30.5, lat=50.5, scene="drones",
      kick="KYIV · WAR", chip="155 DRONES",
      head="RUSSIA'S DRONES HIT RAIL, POWER",
      deck="110 of 155 downed; strikes hit 27 sites.",
      src="Ukrainian Air Force · Ukrinform"),
 dict(n=5, tag="O", region="Europe", lon=13.4, lat=52.5, scene="budget",
      kick="BERLIN · BUDGET", chip="317–260",
      head="GERMANY BACKS A €556BN BUDGET",
      deck="Passed 317–260; new debt of €210.4bn.",
      src="Bundestag · Euronews · DW"),
 dict(n=6, tag="O", region="Africa", lon=39.7, lat=-4.0, scene="court",
      kick="MOMBASA · JUSTICE", chip="GUILTY",
      head="STARVATION-CULT PASTOR CONVICTED",
      deck="Paul Mackenzie is guilty of manslaughter in 123 deaths.",
      src="Mombasa court · BBC · Al Jazeera"),
 dict(n=7, tag="O", region="North America", lon=-75.7, lat=45.4, scene="ottawa",
      kick="OTTAWA · RIGHTS", chip="UPHELD",
      head="TOP COURT UPHOLDS BILL 21",
      deck="Quebec's symbol ban stands, mostly; one clause falls.",
      src="Supreme Court of Canada · CBC"),
 dict(n=8, tag="O", region="Europe", lon=12.5, lat=41.9, scene="hunger",
      kick="ROME · HUNGER", chip="16 HOTSPOTS",
      head="HUNGER WORSENS IN 16 PLACES",
      deck="Gravest in Sudan, South Sudan, Somalia, N. Nigeria, Yemen.",
      src="FAO · WFP · CBC"),
 dict(n=9, tag="R", region="Middle East", lon=34.5, lat=31.5, scene="clinic",
      kick="GAZA CITY · WAR", chip="MSF CLINIC HIT",
      head="STRIKE ON GAZA MSF CLINIC KILLS 2",
      deck="MSF calls it a direct hit; Israel says the two were Hamas men.",
      src="MSF · Israeli military · BBC"),
 dict(n=10, tag="R", region="Asia", lon=77.2, lat=28.6, scene="delhi",
      kick="NEW DELHI", chip="+50% SEATS",
      head="INDIA ENLARGES PARLIAMENT",
      deck="Lok Sabha seats rise by half; a 33% quota for women.",
      src="The Hindu · Reuters"),
 dict(n=11, tag="O", region="Asia", lon=139.7, lat=35.7, scene="skate",
      kick="TOKYO · SPORT", chip="114.81",
      head="MALININ SKATES TO A WORLD RECORD",
      deck="114.81 beats Chen's 113.97 from 2022.",
      src="ISU · Japan Times"),
 dict(n=12, tag="O", region="Latin America", lon=-99.1, lat=19.4, scene="mexico",
      kick="MEXICO CITY", chip="FORMAL PROTEST",
      head="MEXICO PROTESTS A US TIP LINE",
      deck="Sheinbaum files a complaint over the DEA line.",
      src="Mexican presidency · Al Jazeera"),
 dict(n=13, tag="C", region="Middle East", lon=51.5, lat=25.4, scene="f1",
      kick="LUSAIL · F1", chip="LUSAIL",
      head="F1 OPENS IN QATAR AMID FEUD",
      deck="Verstappen and Russell carry their Las Vegas row into Lusail.",
      src="Formula 1"),
]

# ALSO ON: (tag, label, text) — label kept short, text one fact each.
ALSO = [
 ("C", "G20", "Trump: Putin \u201ccan come\u201d to Florida G20, 14\u201315 Dec"),
 ("C", "GDP", "Trump demands probe of \u201cfake\u201d GDP; Q3 revised to 4.3%"),
 ("C", "SERBIA", "Serbia sets early presidential vote for 27 Dec"),
 ("C", "TOKYO CPI", "Tokyo core inflation 2.9% in Nov, above target"),
 ("R", "SEKI", "Japan Senate to vote censure of minister Seki"),
 ("C", "OKINAWA", "Heavy rain, 70mm an hour, hits Okinawa"),
 ("C", "LNG", "Australia: LNG exporters must keep 20% at home"),
 ("C", "DIANA", "Diana Award charity goes into administration"),
 ("R", "WEDDING", "400,000 guests at Bihar lawmaker\u2019s wedding"),
 ("C", "OMAN", "Japan, Oman FMs agree Mideast cooperation"),
 ("C", "CHUBU", "Chubu Electric filed plan after faking quake data"),
 ("R", "PACIFIC", "Japan, Marshall Islands deepen Pacific ties"),
 ("R", "CHIPS", "US curbs remote access to AI chips for China firms"),
 ("R", "BRAZIL", "Brazil blasts \u201cunacceptable\u201d US tariff plans"),
 ("R", "KIM", "Kim tours uranium site, orders wider deployment of tactical nuclear arms"),
 ("R", "TARIFFS", "New Trump tariffs \u201cnot as bad as feared\u201d"),
 ("R", "MILEI", "Milei accuses Brazil, Mexico of funding smears"),
 ("F", "SALES", "Holiday spending seen up 4-6% as Black Friday opens"),
 ("C", "IMAI", "Wife pleads for reporter Yuki Imai, held in Russia"),
 ("C", "RUTTE", "Trump hosts NATO chief Rutte in Florida"),
 ("R", "GAZA", "Katz: Hamas must disarm or 1M Gazans face new offensive"),
 ("R", "WOLFF", "Wolff: no outside offers as he plans Mercedes future"),
 ("R", "KUWAIT", "Drone kills two Italians at air-defence site; Italy and Kuwait blame Iran"),
 ("L", "HORMUZ", "Iran says a tanker hit its mines on an unauthorised route"),
]

NUMBERS = [
 ("65 of 130", "coalition seats; 66 needed", (255, 255, 255)),
 ("+4.2%", "CSI 300 in one day", GOLD),
 ("155", "drones fired; 110 downed", (255, 255, 255)),
 ("\u20ac556bn", "Germany's 2027 budget", (255, 255, 255)),
 ("16", "hunger hotspots, up from 13", SKY),
]

TIMELINE = [
 ("01:00", "NZ final count: Luxon 65 of 130"),
 ("07:00", "Shanghai close: CSI 300 +4.2%"),
 ("08:00", "Ukraine: 110 of 155 drones downed"),
 ("11:35", "Malinin record 114.81, Tokyo"),
 ("17:22", "US reports ship strike"),
 ("18:00", "Wall St early close"),
]

TAG_FULL = {"C": "CONFIRMED", "O": "OFFICIAL", "R": "REPORTED",
            "L": "CLAIM", "F": "FORECAST"}
TAG_COLOR = {"C": TEAL, "O": NAVY, "R": MUSTARD, "L": AMBER, "F": CORAL}
CHIP_BG = {"parliament": NAVY, "market": TEAL, "ship": CORAL}

# Pin disc offsets (dx, dy in px). Every disc centre must sit on DRAWN land —
# verified from the rendered map, never from lon/lat alone. 2 sits inland of
# the China coast; 3 is offset NE onto Iran; 5/8 are split so Berlin and Rome
# discs do not touch; 9 is offset E into the Levant; 10 is offset SE so it
# clears 3's disc; 12 sits on the Tampico wedge (the Americas polygon draws
# Mexico as a thin wedge — disc centre on land, leader to Mexico City);
# 13 is offset SE into Arabia so it clears 9's disc.
PIN_OFF = {2: (-6, -2), 3: (14, -14), 5: (-8, 2), 8: (6, 6), 9: (5, 2),
           10: (5, 6), 12: (1, -4), 13: (4, 8)}

# ---------------------------------------------------------------- helpers
def tw(d, text, font):
    return d.textlength(text, font=font)

def wrap(d, text, font, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if tw(d, t, font) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def block(d, lines, font, x, y, color=INK, leading=None, align="left", max_w=None):
    """Draw lines; returns bottom y. leading defaults to font size + 2."""
    lh = leading or (font.size + 2)
    for ln in lines:
        if align == "center":
            d.text((x + (max_w - tw(d, ln, font)) / 2, y), ln, font=font, fill=color)
        else:
            d.text((x, y), ln, font=font, fill=color)
        y += lh
    return y

def chip(d, x, y, tag):
    """Veracity chip. Returns width used."""
    label = TAG_FULL[tag]
    f = SANS_B(8)
    w = int(tw(d, label, f)) + 10
    col = TAG_COLOR[tag]
    d.rounded_rectangle([x, y, x + w, y + 13], radius=6, fill=col)
    d.text((x + 5, y + 2), label, font=f, fill=(255, 255, 255))
    return w

def art_chip(d, x, y, text, bg, size=8, right=None):
    """Data chip inside art. If right is given, right-align to x=right."""
    f = SANS_B(size)
    w = int(tw(d, text, f)) + 12
    h = size + 8
    if right is not None:
        x = right - w
    d.rounded_rectangle([x, y, x + w, y + h], radius=4, fill=bg)
    d.text((x + 6, y + 3), text, font=f, fill=(255, 255, 255))
    return w

def fit_check(name, lines, max_lines):
    if len(lines) > max_lines:
        print(f"WARN {name}: {len(lines)} lines > {max_lines}: {' / '.join(lines)}")
    return lines

# ---------------------------------------------------------------- scenes
def scene(d, kind, x, y, w, h):
    """Flat 2D scene band inside a panel at (x,y,w,h)."""
    d.rectangle([x, y, x + w, y + h], fill=BAND)
    cx, cy = x + w / 2, y + h / 2
    if kind == "parliament":
        # Parliament semicircle: rows of seats in an arc, teal majority
        # block, coral remainder; one seat short of the 66 needed.
        import math
        d.rectangle([x, y, x + w, y + h], fill=(226, 232, 240))
        base_y = y + h - 8
        ccx = cx
        dots = []
        for rx, ry, step in ((108, 42, 9), (88, 34, 9), (68, 26, 10)):
            n = int(180 / step)
            for i in range(n + 1):
                a = math.radians(i * step)
                dots.append((ccx + rx * math.cos(a), base_y - ry * math.sin(a)))
        for i, (dx, dy) in enumerate(dots):
            col = TEAL if i < len(dots) * 65 // 130 else CORAL
            d.ellipse([dx - 3, dy - 3, dx + 3, dy + 3], fill=col)
        d.rectangle([ccx - 16, base_y - 2, ccx + 16, base_y + 2], fill=INK)
        d.rectangle([ccx - 10, base_y - 12, ccx + 10, base_y - 2], fill=INK)
        art_chip(d, x, y + 4, "65 OF 130", NAVY, size=10, right=x + w - 4)
    elif kind == "market":
        # Candlestick chart climbing to the top-right, mustard arrow.
        d.rectangle([x, y, x + w, y + h], fill=(24, 44, 84))
        for gx in range(x + 14, x + w - 8, 26):
            d.line([gx, y + 6, gx, y + h - 6], fill=(52, 74, 116), width=1)
        import math
        candles = [(14, 58, 44), (44, 52, 40), (74, 56, 46), (104, 62, 52),
                   (134, 68, 58), (164, 74, 64), (194, 80, 70)]
        for ox, hi, lo in candles:
            col = TEAL if ox % 2 == 0 else (90, 200, 160)
            d.line([x + ox + 6, y + h - hi - 8, x + ox + 6, y + h - lo + 4],
                   fill=col, width=2)
            d.rectangle([x + ox, y + h - hi - 2, x + ox + 12, y + h - lo - 2],
                        fill=col)
        pts = [(x + 12, y + h - 18), (x + 70, y + h - 34), (x + 130, y + h - 44),
               (x + 190, y + h - 58), (x + w - 14, y + 12)]
        d.line(pts, fill=MUSTARD, width=3)
        d.polygon([(x + w - 26, y + 8), (x + w - 6, y + 8), (x + w - 16, y + 22)],
                  fill=MUSTARD)
        art_chip(d, x + 28, y + 4, "CSI 300 +4.2%", TEAL, size=10)
    elif kind == "ship":
        # Bulk carrier at dusk: warm sky, plane above, waves below.
        d.rectangle([x, y, x + w, y + h * 2 // 3], fill=(244, 196, 140))
        d.rectangle([x, y + h * 2 // 3, x + w, y + h], fill=SEA)
        # plane, top-right flying right
        px, py = x + w - 60, y + 16
        d.polygon([(px - 22, py + 1), (px + 16, py - 1), (px + 22, py),
                   (px + 16, py + 2), (px - 16, py + 4)], fill=(70, 76, 88))
        d.polygon([(px - 4, py), (px + 4, py - 1), (px + 8, py + 6),
                   (px + 1, py + 4)], fill=(70, 76, 88))
        # hull with hatches + bridge tower
        d.polygon([(x + 16, cy + 2), (x + w - 16, cy + 2), (x + w - 30, cy + 16),
                   (x + 30, cy + 16)], fill=(52, 52, 58))
        for hx in (x + 34, x + 76, x + 118, x + 160):
            d.rectangle([hx, cy - 8, hx + 34, cy + 2], fill=(120, 110, 96))
        d.rectangle([x + w - 52, cy - 18, x + w - 34, cy + 2], fill=(240, 240, 235))
        d.rectangle([x + w - 48, cy - 24, x + w - 38, cy - 18], fill=(240, 240, 235))
        # smoke + flame at the stern
        d.ellipse([x + 22, cy - 14, x + 34, cy - 2], fill=CORAL)
        d.ellipse([x + 26, cy - 11, x + 30, cy - 5], fill=MUSTARD)
        for wx in range(x + 8, x + w - 8, 24):
            d.arc([wx, y + h - 12, wx + 20, y + h + 2], 180, 360, fill=(255, 255, 255),
                  width=2)
        art_chip(d, x + 28, y + 4, "SHIP DISABLED", CORAL, size=10)
    elif kind == "drones":
        # Night sky, city silhouette, drone swarm, one burst.
        d.rectangle([x, y, x + w, y + h], fill=(28, 36, 58))
        for sx, sy in [(x + 12, y + 6), (x + 40, y + 10), (x + 70, y + 5),
                       (x + 110, y + 8), (x + 150, y + 6), (x + 172, y + 10)]:
            d.ellipse([sx - 1, sy - 1, sx + 1, sy + 1], fill=(255, 255, 255))
        for bx, bw_, bh in [(x + 4, 26, 14), (x + 34, 20, 20), (x + 58, 30, 11),
                            (x + 92, 22, 17), (x + 118, 28, 13), (x + 150, 24, 18)]:
            d.rectangle([bx, y + h - bh, bx + bw_, y + h], fill=(16, 20, 34))
            for wy in range(y + h - bh + 3, y + h - 2, 6):
                d.rectangle([bx + 4, wy, bx + 7, wy + 2], fill=MUSTARD)
        for dx, dy in [(x + 96, y + 8), (x + 122, y + 14), (x + 144, y + 9)]:
            d.line([dx - 5, dy, dx + 5, dy], fill=(200, 205, 210), width=1)
            d.ellipse([dx - 2, dy - 2, dx + 2, dy + 2], fill=(200, 205, 210))
        d.ellipse([x + 58, y + 4, x + 74, y + 20], fill=MUSTARD)
        d.ellipse([x + 62, y + 8, x + 70, y + 16], fill=CORAL)
        art_chip(d, x, y, "155 DRONES", INK, size=8, right=x + w - 4)
    elif kind == "budget":
        # Reichstag: long hall, glass dome, flag.
        d.rectangle([x, y, x + w, y + h], fill=(226, 232, 240))
        d.rectangle([x + 14, y + h - 12, x + w - 14, y + h - 6], fill=(150, 142, 126))
        d.rectangle([x + 20, y + 16, x + w - 20, y + h - 12], fill=(196, 188, 168))
        for cx0 in range(x + 26, x + w - 26, 16):
            d.rectangle([cx0, y + 20, cx0 + 4, y + h - 12], fill=(120, 112, 96))
        d.pieslice([cx - 16, y + 2, cx + 16, y + 30], 180, 360, fill=SKY,
                   outline=INK, width=1)
        d.line([cx, y + 2, cx, y - 2], fill=INK, width=1)
        d.rectangle([cx + 1, y - 2, cx + 12, y + 3], fill=CORAL)
        art_chip(d, x, y, "317–260", INK, size=8, right=x + w - 4)
    elif kind == "court":
        # Courthouse: pediment, columns, steps; flag at the side.
        d.rectangle([x, y, x + w, y + h], fill=(226, 232, 240))
        d.polygon([(x + 30, y + 8), (cx, y - 2), (x + w - 30, y + 8)], fill=(150, 142, 126))
        for cx0 in (x + 40, x + 62, x + 84, x + 106):
            d.rectangle([cx0, y + 10, cx0 + 5, y + h - 8], fill=(240, 236, 224))
        d.rectangle([x + 30, y + h - 8, x + w - 30, y + h - 4], fill=(150, 142, 126))
        d.line([x + w - 16, y + 4, x + w - 16, y + h - 8], fill=INK, width=1)
        d.rectangle([x + w - 15, y + 4, x + w - 4, y + 10], fill=CORAL)
        art_chip(d, x, y, "GUILTY", INK, size=8, right=x + w - 4)
    elif kind == "ottawa":
        # Parliament block with tower + Canadian flag.
        d.rectangle([x, y, x + w, y + h], fill=(226, 232, 240))
        d.rectangle([x + 16, y + 14, x + w - 16, y + h - 6], fill=(196, 188, 168))
        d.rectangle([cx - 8, y + 2, cx + 8, y + 14], fill=(150, 142, 126))
        d.polygon([(cx - 8, y + 2), (cx, y - 4), (cx + 8, y + 2)], fill=(150, 142, 126))
        for wx in range(x + 22, x + w - 22, 14):
            d.rectangle([wx, y + 18, wx + 6, y + 26], fill=(90, 82, 70))
        d.rectangle([x + 8, y + 6, x + 22, y + 14], fill=(255, 255, 255))
        d.rectangle([x + 8, y + 6, x + 11, y + 14], fill=CORAL)
        d.rectangle([x + 19, y + 6, x + 22, y + 14], fill=CORAL)
        d.ellipse([x + 13, y + 8, x + 17, y + 12], fill=CORAL)
        art_chip(d, x, y, "UPHELD", INK, size=8, right=x + w - 4)
    elif kind == "hunger":
        # Globe with wheat stalks.
        d.rectangle([x, y, x + w, y + h], fill=(226, 232, 240))
        d.ellipse([x + 10, y + 4, x + 42, y + h - 4], fill=SEA)
        d.ellipse([x + 18, y + 8, x + 28, y + 18], fill=LAND)
        d.ellipse([x + 26, y + 20, x + 38, y + 30], fill=LAND)
        for sx in (x + 62, x + 78, x + 94):
            d.line([sx, y + h - 4, sx, y + 8], fill=MUSTARD, width=2)
            for gy in range(y + 10, y + 22, 5):
                d.ellipse([sx - 3, gy, sx + 3, gy + 4], fill=MUSTARD)
        d.ellipse([x + w - 34, y + 6, x + w - 22, y + 18], fill=(205, 180, 140))
        d.ellipse([x + w - 32, y + 8, x + w - 24, y + 16], fill=(235, 220, 190))
        art_chip(d, x, y, "16 HOTSPOTS", INK, size=8, right=x + w - 4)
    elif kind == "clinic":
        # White clinic block, red cross sign, ambulance cross.
        d.rectangle([x, y, x + w, y + h], fill=(226, 232, 240))
        d.rectangle([x + 30, y + 8, x + w - 30, y + h - 4], fill=(255, 255, 255),
                    outline=INK, width=1)
        d.rectangle([x + 40, y + 16, x + 52, y + 26], fill=CORAL)
        d.rectangle([x + 44, y + 12, x + 48, y + 30], fill=CORAL)
        d.rectangle([x + w - 26, y + 12, x + w - 8, y + 20], fill=(255, 255, 255),
                    outline=CORAL, width=1)
        d.rectangle([x + w - 22, y + 15, x + w - 12, y + 17], fill=CORAL)
        d.rectangle([x + w - 18, y + 13, x + w - 16, y + 19], fill=CORAL)
        art_chip(d, x, y, "MSF CLINIC HIT", INK, size=8, right=x + w - 4)
    elif kind == "delhi":
        # Circular parliament colonnade + seat dots.
        d.rectangle([x, y, x + w, y + h], fill=(226, 232, 240))
        d.ellipse([x + 20, y + 6, x + w - 20, y + h - 6], fill=(196, 188, 168))
        d.ellipse([x + 30, y + 12, x + w - 30, y + h - 12], fill=(226, 232, 240))
        for a in range(0, 360, 30):
            import math
            dx = cx + 52 * math.cos(math.radians(a))
            dy = cy + 10 * math.sin(math.radians(a))
            d.ellipse([dx - 2, dy - 2, dx + 2, dy + 2], fill=TEAL)
        d.rectangle([cx - 3, y + 2, cx + 3, y + 10], fill=CORAL)
        art_chip(d, x, y, "+50% SEATS", INK, size=8, right=x + w - 4)
    elif kind == "skate":
        # Ice rink, skater mid-spin, motion arcs.
        d.rectangle([x, y, x + w, y + h], fill=(226, 232, 240))
        d.rectangle([x, y + h - 10, x + w, y + h], fill=(190, 220, 235))
        d.arc([x + 30, y + 2, x + 90, y + h + 6], 200, 340, fill=SKY, width=2)
        # skater: head, torso, arms, one leg, blade
        sx, sy = cx + 8, cy - 2
        d.ellipse([sx - 4, sy - 14, sx + 4, sy - 6], fill=INK)
        d.line([sx, sy - 6, sx - 2, sy + 6], fill=INK, width=3)
        d.line([sx - 2, sy - 2, sx - 14, sy - 8], fill=INK, width=2)
        d.line([sx - 2, sy - 2, sx + 10, sy - 10], fill=INK, width=2)
        d.line([sx - 2, sy + 6, sx - 12, sy + 12], fill=INK, width=2)
        d.line([sx - 12, sy + 12, sx + 6, sy + 12], fill=(200, 200, 200), width=2)
        d.line([sx - 2, sy + 6, sx + 8, sy + 10], fill=INK, width=2)
        art_chip(d, x, y, "114.81", INK, size=8, right=x + w - 4)
    elif kind == "mexico":
        # Two flags on poles: Mexico tricolour + US stripes.
        d.rectangle([x, y, x + w, y + h], fill=(226, 232, 240))
        d.line([x + 34, y + 6, x + 34, y + h - 4], fill=INK, width=2)
        d.line([x + 84, y + 6, x + 84, y + h - 4], fill=INK, width=2)
        for i, col in enumerate([(0, 122, 61), (255, 255, 255), CORAL]):
            d.rectangle([x + 36 + i * 10, y + 6, x + 46 + i * 10, y + 18], fill=col)
        d.ellipse([x + 43, y + 9, x + 49, y + 15], fill=(120, 90, 40))
        for i in range(4):
            d.rectangle([x + 86, y + 6 + i * 3, x + 116, y + 9 + i * 3],
                        fill=CORAL if i % 2 == 0 else (255, 255, 255))
        d.rectangle([x + 86, y + 6, x + 98, y + 12], fill=NAVY)
        d.ellipse([cx - 4, y + h - 8, cx + 4, y + h - 2], fill=MUSTARD)
        art_chip(d, x, y, "FORMAL PROTEST", INK, size=8, right=x + w - 4)
    elif kind == "f1":
        d.polygon([(x + 12, cy + 6), (x + 34, cy - 2), (x + 58, cy - 4), (x + 78, cy + 2),
                   (x + 82, cy + 8), (x + 14, cy + 10)], fill=CORAL)
        d.ellipse([x + 24, cy + 6, x + 36, cy + 18], fill=INK)
        d.ellipse([x + 62, cy + 6, x + 74, cy + 18], fill=INK)
        for r in range(3):
            for c in range(3):
                d.rectangle([x + w - 26 + c * 6, y + 8 + r * 6, x + w - 21 + c * 6,
                             y + 13 + r * 6], fill=INK if (r + c) % 2 == 0 else (255, 255, 255))
        art_chip(d, x, y, "LUSAIL", INK, size=8, right=x + w - 4)

# ---------------------------------------------------------------- map
N_AMERICA = [(-168,66),(-158,71),(-140,70),(-130,71),(-120,72),(-110,73),(-100,72),
 (-95,80),(-88,74),(-82,72),(-76,71),(-68,66),(-64,60),(-56,52),(-59,47),(-65,44),
 (-70,42),(-74,39),(-76,35),(-80,32),(-81,30),(-81,27),(-80,25.5),(-82,26.5),
 (-84,29),(-86,29.5),(-88,29.5),(-90,29),(-91,28),(-94,29),(-97,26),(-97,22),
 (-95,19),(-93,17),(-91,15),(-88,14),(-85,13),(-83,11),(-81,9),(-79,9),(-76,6),
 (-80,4),(-80,0),(-81,-3),(-80,-6),(-77,-11),(-74,-16),(-71,-18),(-70,-22),
 (-70,-30),(-71,-38),(-73,-45),(-73,-52),(-70,-54),(-68,-50),(-66,-44),(-62,-40),
 (-58,-36),(-53,-33),(-48,-28),(-46,-24),(-40,-20),(-37,-12),(-35,-8),(-38,-5),
 (-44,-3),(-50,0),(-51,4),(-55,5),(-60,8),(-66,10),(-72,8),(-76,6),(-79,9)]
S_AMERICA = [(-79,9),(-76,6),(-72,8),(-66,10),(-60,8),(-55,5),(-51,4),(-50,0),
 (-44,-3),(-38,-5),(-35,-8),(-37,-12),(-40,-20),(-46,-24),(-48,-28),(-53,-33),
 (-58,-36),(-62,-40),(-66,-44),(-68,-50),(-70,-54),(-73,-52),(-73,-45),(-71,-38),
 (-70,-30),(-70,-20),(-72,-15),(-76,-10),(-79,-5),(-81,0),(-80,5)]
AFRICA = [(-17,15),(-16,20),(-12,25),(-9,30),(-5,35),(0,36),(8,37),(11,34),(15,32),
 (20,32),(25,31),(30,31),(33,28),(36,27),(38,22),(39,18),(41,14),(44,11),(48,11),
 (51,10),(48,5),(45,0),(41,-5),(40,-10),(37,-15),(35,-20),(33,-25),(30,-30),
 (27,-33),(22,-35),(19,-33),(16,-30),(14,-25),(12,-18),(11,-12),(9,-5),(9,0),
 (9,4),(5,4),(-2,5),(-8,4),(-12,8),(-15,11)]
EURASIA = [(-9,37),(-9,43),(-4,48),(-2,50),(0,51),(3,53),(6,55),(8,57),(10,59),
 (14,58),(18,56),(21,55),(23,58),(26,60),(30,62),(35,65),(40,67),(45,68),(50,69),
 (55,70),(60,71),(65,72),(70,73),(75,74),(80,75),(90,76),(100,77),(110,76),
 (120,73),(130,72),(140,72),(150,71),(160,70),(170,67),(178,65),(175,62),(170,60),
 (165,58),(162,55),(160,52),(158,48),(156,44),(152,42),(148,40),(144,40),(142,42),
 (141,45),(140,40),(138,37),(136,35),(134,33),(132,32),(130,31),(128,33),(127,35),
 (128,37),(127.5,39.5),(126.5,41),(124,41),(122,39),(121,36),(120,33),(119,30),
 (117,27),(115,24),(113,22),(110,20),(109,18),(108,14),(106,10),(104,9),(102,7),
 (100,6),(99,9),(98,12),(97,15),(95,16),(93,20),(91,22),(89,22),(87,21),(85,19),
 (83,17),(81,14),(80,10),(78,8),(77,8),(76,10),(74,14),(72,19),(70,21),(68,23),
 (66,25),(63,25),(61,25),(58,25),(57,26),(56,27),(55,26),(53,26),(51,27),(50,29),
 (49,30),(47,30),(44,29),(42,28),(40,29),(38,30),(36,31),(35,31.5),(34.5,32),
 (34.8,33),(35.5,34),(35.8,35.5),(34,36),(33,36),(30,36),(27,37),(26,38),
 (24,38),(22,37),(20,39),(18,40),(16,40),(14,42),(12,44),(10,44),(8,44),(6,43),
 (3,43),(1,41),(0,39),(-2,37),(-5,36),(-9,37)]
ISLANDS = [(95,5),(100,0),(104,-3),(106,-6),(110,-8),(115,-8.5),(120,-9.5),(125,-9),
 (130,-6),(135,-4),(140,-8),(136,-4),(132,-1),(128,1),(124,1),(120,1),(116,2),
 (112,3),(108,2),(104,1),(100,4)]
AUSTRALIA = [(113,-22),(114,-30),(115,-35),(120,-34),(125,-32),(129,-32),(132,-32),
 (135,-35),(138,-35),(140,-38),(145,-38),(150,-37),(153,-32),(153,-27),(150,-22),
 (146,-19),(142,-15),(142,-11),(137,-12),(135,-15),(132,-12),(130,-13),(126,-14),
 (122,-17),(118,-20)]
UK = [(-5,50),(-3,53),(-5,56),(-2,58),(0,53),(1,51)]
JAPAN = [(130,31),(132,33),(135,34),(137,35),(139,36),(140,38),(141,40),(142,42),
 (143,44),(141,43),(140,40),(138,37),(136,35),(133,34),(131,32)]
NZ = [(159,-45),(162,-42),(166,-40),(169,-38),(167,-37),(164,-41),(160,-44)]
ARABIA = [(38,27),(39,24),(40,21),(42,18),(43,14),(44,12.5),(47,13),(50,14.5),
 (53,16),(56,18),(58.5,20),(59,22.5),(57.5,25),(55,26),(52,26.5),(50.5,29),
 (48,29.5),(45,29),(42,28),(39,28)]
JAPAN_LINE = [(130,31),(132,33),(134,34),(136,35),(138,35.5),(139.5,36.5),
 (140.5,38.5),(141.5,40.5),(142.5,42.5),(143.5,44)]
UK_LINE = [(-5,50),(-4,52),(-3,54),(-2,56),(-1,57.5),(0,54),(1,51.5)]
NZ_NORTH = [(165,-36.5),(166.5,-38),(168,-39.5),(166.8,-41.2)]
NZ_SOUTH = [(164.5,-40.5),(162.5,-42.5),(160.5,-44.5),(159.5,-46)]
ISLANDS_LINE = [(95,5),(100,1),(104,-3),(107,-6.5),(111,-7.5),(115,-8.5),
 (120,-9.5),(125,-9),(130,-5),(136,-4),(140,-7)]

# ---------------------------------------------------------------- layout
def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    X0, CW = 24, 976

    # Masthead
    d.text((W / 2, 12), "THE DAY IN WORLD NEWS", font=SANS_B(12), fill=CORAL,
           anchor="ma")
    d.text((W / 2, 28), "FRIDAY 27 NOVEMBER 2026", font=SERIF_B(40), fill=INK,
           anchor="ma")
    d.line([X0, 82, X0 + CW, 82], fill=RULE, width=2)
    tick = ("PACIFIC ARCHER DISABLED IN GULF OF OMAN  \u2022  CSI 300 JUMPS 4.2%  "
            "\u2022  LUXON ONE SEAT SHORT IN NZ")
    d.text((W / 2, 90), tick, font=SERIF(13), fill=CORAL, anchor="ma")
    total = len(PANELS) + len(ALSO)
    d.text((W / 2, 112), f"{total} STORIES  \u2022  7 REGIONS  \u2022  ONE DAY",
           font=SANS_B(13), fill=INK, anchor="ma")

    # Region bar (counts computed from data)
    regions = ["Asia", "North America", "Europe", "Middle East",
               "Latin America", "Oceania", "Africa"]
    rcol = {"Asia": TEAL, "North America": NAVY, "Europe": MUSTARD,
            "Middle East": CORAL, "Latin America": (120, 90, 160),
            "Oceania": (60, 140, 160), "Africa": (90, 140, 70)}
    rlab = {"Asia": "ASIA", "North America": "N AMERICA", "Europe": "EUROPE",
            "Middle East": "M EAST", "Latin America": "LATAM", "Oceania": "OCEANIA",
            "Africa": "AFRICA"}
    counts = {r: 0 for r in regions}
    for p in PANELS:
        counts[p["region"]] += 1
    for r in ALSO_REG:
        counts[r] += 1
    assert sum(counts.values()) == total, (counts, total)
    widths = {r: CW * counts[r] / total for r in regions}
    for _ in range(20):
        need = {r: tw(d, f"{rlab[r]} {counts[r]}", SANS_B(8)) + 8 for r in regions}
        short = [r for r in regions if widths[r] < need[r]]
        if not short:
            break
        deficit = sum(need[r] - widths[r] for r in short)
        donors = [r for r in regions if widths[r] > need[r]]
        spare = sum(widths[r] - need[r] for r in donors)
        if spare <= 0:
            break
        for r in short:
            widths[r] = need[r]
        for r in donors:
            widths[r] -= deficit * (widths[r] - need[r]) / spare
    rx = X0
    for r in regions:
        seg = widths[r]
        d.rectangle([rx, 132, rx + seg - 1, 152], fill=rcol[r])
        lab = f"{rlab[r]} {counts[r]}"
        if tw(d, lab, SANS_B(8)) <= seg - 6:
            d.text((rx + seg / 2, 138), lab, font=SANS_B(8),
                   fill=(255, 255, 255), anchor="ma")
        elif tw(d, str(counts[r]), SANS_B(8)) <= seg - 4:
            d.text((rx + seg / 2, 138), str(counts[r]), font=SANS_B(8),
                   fill=(255, 255, 255), anchor="ma")
        rx += seg

    # UTC timeline strip
    d.rectangle([X0, 158, X0 + CW, 182], fill=BAND)
    cell = CW / len(TIMELINE)
    for i, (t, label) in enumerate(TIMELINE):
        cx = X0 + i * cell
        d.text((cx + 10, 161), t, font=SANS_B(9), fill=CORAL)
        d.text((cx + 10, 171), label, font=SANS(8), fill=MUTED)
        if i:
            d.line([cx, 162, cx, 178], fill=(200, 186, 160), width=1)

    # Panels
    def panel(p, x, y, w, h, hero):
        d.rectangle([x, y, x + w, y + h], fill=PAPER, outline=(200, 186, 160))
        sh = 76 if hero else 38
        scene(d, p["scene"], x + 1, y + 1, w - 2, sh)
        # number badge
        d.ellipse([x + 6, y + 6, x + 22, y + 22], fill=INK)
        num = str(p["n"])
        d.text((x + 14, y + 8), num, font=SANS_B(10 if len(num) == 1 else 9),
               fill=(255, 255, 255), anchor="ma")
        # kicker + inline veracity chip
        ky = y + sh + 5
        kf = SANS_B(9)
        d.text((x + 8, ky), p["kick"], font=kf, fill=CORAL)
        chip(d, x + 8 + int(tw(d, p["kick"], kf)) + 5, ky - 1, p["tag"])
        hf = SANS_B(20 if hero else 15)
        df = SANS(10)
        hl = fit_check(f"head{p['n']}", wrap(d, p["head"], hf, w - 16),
                       2 if hero else 2)
        hy = ky + 14
        block(d, hl, hf, x + 8, hy, leading=(22 if hero else 16))
        dy = hy + len(hl) * (22 if hero else 16) + 2
        dl = fit_check(f"deck{p['n']}", wrap(d, p["deck"], df, w - 16), 2)
        block(d, dl, df, x + 8, dy, color=MUTED, leading=11)
        if hero:
            wy = dy + len(dl) * 11 + 3
            wf = SANS_B(10)
            d.text((x + 8, wy), "WHY IT MATTERS", font=wf, fill=CORAL)
            wx = x + 8 + int(tw(d, "WHY IT MATTERS ", wf))
            d.text((wx, wy), p["why"], font=SANS(10), fill=INK)
        d.text((x + 8, y + h - 13), p["src"], font=SANS(8), fill=MUTED)

    # Heroes (3 x 261) + numbers sidebar (169)
    for i, p in enumerate(PANELS[:3]):
        panel(p, X0 + i * (261 + 8), 190, 261, 202, True)
    sx = X0 + 3 * 261 + 2 * 8 + 8
    d.rectangle([sx, 190, sx + 169, 392], fill=NAVY)
    d.text((sx + 10, 198), "THE DAY IN NUMBERS", font=SANS_B(11), fill=GOLD)
    for i, (num, label, col) in enumerate(NUMBERS):
        ey = 224 + i * 33
        d.text((sx + 10, ey), num, font=SERIF_B(20), fill=col)
        d.text((sx + 10, ey + 23), label, font=SANS(8), fill=(205, 215, 230))

    # Small panels: 2 rows x 5
    for row in range(2):
        for col in range(5):
            p = PANELS[3 + row * 5 + col]
            panel(p, X0 + col * (187 + 10), 400 + row * 136, 187, 128, False)

    # Map + ALSO ON
    d.text((X0, 676), "THE WORLD \u2014 13 PINNED STORIES", font=SANS_B(11), fill=INK)
    d.text((512, 676), "ALSO ON \u2014 24 MORE STORIES", font=SANS_B(11), fill=INK)
    map_box = (X0, 692, 500, 916)
    d.rectangle(map_box, fill=(208, 226, 236), outline=(200, 186, 160))
    mx0, my0, mw, mh = X0 + 4, 696, 468, 200
    lon0, lon1, lat0, lat1 = -168, 192, 84, -58
    def proj(lon, lat):
        return (mx0 + (lon - lon0) * mw / (lon1 - lon0),
                my0 + (lat0 - lat) * mh / (lat0 - lat1))
    for poly, col in [(N_AMERICA, LAND), (AFRICA, LAND), (EURASIA, LAND),
                      (ARABIA, LAND), (ISLANDS, LAND2), (AUSTRALIA, LAND2),
                      (UK, LAND2), (JAPAN, LAND2), (NZ, LAND2)]:
        d.polygon([proj(lo, la) for lo, la in poly], fill=col)
    for line, wd in [(JAPAN_LINE, 7), (UK_LINE, 6), (NZ_NORTH, 16),
                     (NZ_SOUTH, 16), (ISLANDS_LINE, 5)]:
        d.line([proj(lo, la) for lo, la in line], fill=LAND2, width=wd,
               joint="curve")
    for p in PANELS:
        tx, ty = proj(p["lon"], p["lat"])
        dx, dy = PIN_OFF.get(p["n"], (0, 0))
        px, py = tx + dx, ty + dy
        if (dx, dy) != (0, 0):
            d.line([tx, ty, px, py], fill=INK, width=1)
        d.ellipse([tx - 2, ty - 2, tx + 2, ty + 2], fill=INK)
        d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=CORAL,
                  outline=(255, 255, 255), width=2)
        d.text((px, py - 1), str(p["n"]), font=SANS_B(9 if p["n"] < 10 else 8),
               fill=(255, 255, 255), anchor="ma")
    d.text((X0, 920), "REGIONS: ASIA 12 \u2022 N. AMERICA 6 \u2022 EUROPE 6 \u2022 MIDDLE EAST 6 "
           "\u2022 LATIN AMERICA 3 \u2022 OCEANIA 3 \u2022 AFRICA 1",
           font=SANS(8), fill=MUTED)
    d.text((X0, 932), "Pins 1\u201313 match the panel numbers above. Discs are offset with "
           "leader lines where coasts are crowded.",
           font=SANS(8), fill=MUTED)

    # ALSO ON list: 2 columns x 12 rows
    for i, (tag, label, text) in enumerate(ALSO):
        col, row = divmod(i, 12)
        ax = 512 + col * 246
        ay = 692 + row * 20
        d.rectangle([ax, ay + 1, ax + 12, ay + 13], fill=TAG_COLOR[tag])
        d.text((ax + 6, ay + 1), tag, font=SANS_B(8), fill=(255, 255, 255),
               anchor="ma")
        f = SANS_B(9)
        rf = SANS(9)
        kw = label + ":"
        kw_w = int(tw(d, kw, f))
        gap = 6
        words = text.split()
        lines, cur, limit = [], "", 222 - kw_w - gap
        for w in words:
            t = (cur + " " + w).strip()
            if tw(d, t, rf) <= limit:
                cur = t
            else:
                if cur:
                    lines.append(cur)
                cur = w
                limit = 222
        if cur:
            lines.append(cur)
        lines = fit_check(f"also{i+14}", lines, 2)
        d.text((ax + 16, ay + 1), kw, font=f, fill=INK)
        if lines:
            d.text((ax + 16 + kw_w + gap, ay + 1), lines[0], font=rf, fill=INK)
        if len(lines) > 1:
            d.text((ax + 16, ay + 12), lines[1], font=rf, fill=INK)

    # DATE CHECK
    d.rectangle([X0, 944, X0 + CW, 978], outline=CORAL, width=2, fill=(255, 244, 240))
    dc = ("DATE CHECK \u2014 Wires read up to 23:30 UTC, Fri 27 Nov 2026. Every story "
          "here was reported, or still developing, on 27 Nov in at least one time "
          "zone. Left out: Las Vegas GP, Verstappen\u2019s win (22 Nov); Trump\u2013Putin "
          "APEC meeting, Shenzhen (19 Nov); FCC satellite approval (25 Nov); de Cos "
          "ECB pick (26 Nov); Musk SpaceX share gift (26 Nov). Not yet: Netanyahu Iran decision; Qatar GP qualifying "
          "(Sat 28 Nov).")
    dl = fit_check("datecheck", wrap(d, dc, SANS(8), CW - 24), 3)
    block(d, dl, SANS(8), X0 + 10, 948, leading=11)

    # Footer
    d.text((X0, 984), "Sources: Reuters, AP, AFP, BBC, Al Jazeera, Xinhua, Kyodo, RNZ, "
           "Electoral Commission, US Central Command, FAO, WFP, ISU.",
           font=SANS(8), fill=MUTED)
    d.text((X0, 996), "Drawn in code \u2014 flat vector, no photographs. HOW SURE: OFFICIAL = "
           "the authority's own word \u2022 CONFIRMED = 2+ independent outlets \u2022 "
           "REPORTED = carried by named outlets \u2022 CLAIM = one side's word, unverified "
           "\u2022 FORECAST = a projection.",
           font=SANS(8), fill=MUTED)

    img.save(OUT)
    print("saved", OUT, os.path.getsize(OUT), "bytes")

ALSO_REG = ["North America", "North America", "Europe", "Asia", "Asia", "Asia",
            "Oceania", "Europe", "Asia", "Asia", "Asia", "Oceania", "Asia",
            "Latin America", "Asia", "North America", "Latin America",
            "North America", "Asia", "North America", "Middle East", "Europe",
            "Middle East", "Middle East"]

if __name__ == "__main__":
    main()
