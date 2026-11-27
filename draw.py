#!/usr/bin/env python3
"""Draw the news-image-20261127 front page: one day of world news, Friday 27 November 2026.
Deterministic: no network, no clock, no randomness. Writes entry.png (1024x1024)."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

PAPER = (247, 243, 232)
INK = (17, 17, 17)
RED = (163, 18, 31)
NAVY = (27, 42, 74)
GREY = (90, 86, 78)
LINE = (120, 110, 95)

REGIONS = [
    ("N AMERICA", 4, (139, 26, 26)),
    ("EUROPE", 9, (31, 78, 121)),
    ("MID EAST", 11, (122, 106, 0)),
    ("ASIA-PAC", 4, (46, 125, 50)),
    ("AFRICA", 3, (106, 61, 154)),
    ("LATIN AM", 1, (181, 101, 29)),
    ("BUSINESS", 2, (68, 68, 68)),
    ("TECH", 2, (15, 118, 110)),
    ("SPORT", 7, (124, 45, 18)),
]

_cache = {}


def font(path, size):
    key = (path, size)
    if key not in _cache:
        _cache[key] = ImageFont.truetype(path, size)
    return _cache[key]


def text_w(d, s, f):
    return d.textlength(s, font=f)


def wrap(d, text, f, width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if text_w(d, trial, f) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(d, x, y, text, f, width, fill=INK, leading=None, max_lines=None):
    if leading is None:
        leading = f.size + 3
    lines = wrap(d, text, f, width)
    if max_lines:
        lines = lines[:max_lines]
    for ln in lines:
        d.text((x, y), ln, font=f, fill=fill)
        y += leading
    return y


def badge(d, x, y, kind):
    # small green circled letter: C confirmed, R reported, O official
    r = 7
    d.ellipse([x, y, x + 2 * r, y + 2 * r], outline=(34, 120, 60), width=1)
    d.text((x + 4, y + 1), kind, font=font(SANS_B, 9), fill=(34, 120, 60))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # outer frame
    d.rectangle([4, 4, W - 5, H - 5], outline=RED, width=3)
    d.rectangle([9, 9, W - 10, H - 10], outline=RED, width=1)

    x0, x1 = 18, W - 18

    # ---- kicker line ----
    d.text((x0, 14), "ONE DAY OF WORLD NEWS", font=font(SANS_B, 13), fill=RED)
    right = "43 STORIES  \u00b7  9 REGIONS  \u00b7  EVERY ONE FROM FRIDAY 27 NOVEMBER 2026"
    d.text((x1 - text_w(d, right, font(SANS_B, 11)), 16), right,
           font=font(SANS_B, 11), fill=INK)

    # ---- masthead ----
    d.text((x0, 30), "Friday 27 November 2026", font=font(SERIF, 60), fill=INK)
    d.line([x0, 100, x1, 100], fill=INK, width=2)

    # ---- ticker under masthead ----
    tick = "EU summit fails on budget  \u00b7  US disables ship fleeing Iran  \u00b7  NZ hung parliament: coalition one seat short"
    d.text((x0, 106), tick, font=font(SANS, 12), fill=INK)

    # ---- region bar (colour segments) + legend line ----
    y = 124
    total = sum(c for _, c, _ in REGIONS)
    bx = x0
    bar_w = x1 - x0
    for name, count, col in REGIONS:
        seg = bar_w * count / total
        d.rectangle([bx, y, bx + seg - 1, y + 13], fill=col)
        bx += seg
    lx = x0
    for name, count, col in REGIONS:
        d.rectangle([lx, y + 18, lx + 8, y + 26], fill=col)
        lab = "%s %d" % (name, count)
        d.text((lx + 11, y + 17), lab, font=font(SANS_B, 9), fill=col)
        lx += 11 + text_w(d, lab, font(SANS_B, 9)) + 12

    # ---- the day in UTC ----
    y = 158
    d.text((x0, y), "THE DAY IN UTC", font=font(SANS_B, 12), fill=RED)
    timeline = [
        ("01:35", "NZ final count: coalition one seat short"),
        ("09:02", "UN warns famine risks rising"),
        ("14:12", "EU summit ends, no budget deal"),
        ("14:37", "Karachi collapse toll rises to 8"),
        ("15:40", "Norse Atlantic files for bankruptcy"),
        ("17:56", "US disables ship leaving Iran"),
    ]
    ty = y + 20
    d.line([x0 + 4, ty + 5, x1 - 4, ty + 5], fill=LINE, width=1)
    slot = (x1 - x0) / 6
    for i, (t, label) in enumerate(timeline):
        cx = x0 + slot * i + slot / 2
        d.ellipse([cx - 4, ty + 1, cx + 4, ty + 9], fill=RED)
        d.text((cx - 14, ty + 12), t, font=font(SANS_B, 10), fill=RED)
        lines = wrap(d, label, font(SANS, 9), slot - 8)
        ly = ty + 26
        for ln in lines[:2]:
            d.text((cx - slot / 2 + 4, ly), ln, font=font(SANS, 9), fill=INK)
            ly += 11

    # ---- the day in numbers ----
    y = 230
    d.text((x0, y), "THE DAY IN NUMBERS", font=font(SANS_B, 12), fill=RED)
    nums = [
        ("€45bn", "Ukraine loan left in limbo"),
        ("155", "Russian drones fired at Ukraine"),
        ("65", "NZ coalition seats, one short"),
        ("17.6%", "China chip index record jump"),
        ("$97", "Brent crude, a barrel"),
        ("8", "killed in Karachi collapse"),
        ("50", "Houthi targets hit in Yemen"),
        ("16", "UN hunger hotspots"),
    ]
    ny = y + 18
    colw = (x1 - x0) / 8
    for i, (big, small) in enumerate(nums):
        cx = x0 + colw * i
        d.text((cx + 4, ny), big, font=font(SANS_B, 19), fill=INK)
        lines = wrap(d, small, font(SANS, 8), colw - 8)
        ly = ny + 24
        for ln in lines[:2]:
            d.text((cx + 4, ly), ln, font=font(SANS, 8), fill=GREY)
            ly += 10

    # ---- black ticker strip ----
    y = 296
    d.rectangle([x0, y, x1, y + 18], fill=INK)
    strip = "27 NOV  |  EU SUMMIT FAILS  \u00b7  US SHIP SEIZED OFF IRAN  \u00b7  NZ HUNG PARLIAMENT  \u00b7  CHINA STOCKS SURGE  \u00b7  155 DRONES AT UKRAINE"
    d.text((x0 + 6, y + 3), strip, font=font(SANS_B, 11), fill=(255, 255, 255))

    # ---- three lead stories ----
    leads = [
        dict(chip="NO DEAL", col=(31, 78, 121),
             head="EU leaders end summit with no budget deal; €45bn Ukraine loan in limbo",
             deck="After 12 hours in Brussels, leaders leave the 2028–34 budget and the Ukraine loan undecided until December.",
             why="WHY IT MATTERS: Kyiv's 2027 funding hangs on a December retry.",
             src="Sources: AP · DW · CNBC",
             art="eu"),
        dict(chip="SHIP SEIZED", col=(15, 90, 100),
             head="US disables ship fleeing Iran as tankers burn in the Strait of Hormuz",
             deck="US forces stop a vessel trying to leave Iran; two tankers hit mines and catch fire near Oman. Trump says victory is “at hand”.",
             why="WHY IT MATTERS: The Gulf shipping war now threatens world oil supply.",
             src="Sources: Reuters · Al Jazeera · Anadolu",
             art="ship"),
        dict(chip="65–65", col=(46, 125, 50),
             head="New Zealand hung parliament: ruling coalition one seat short",
             deck="The final count gives the centre-right bloc 65 of 130 seats; a seven-seat centrist party now decides the next government.",
             why="WHY IT MATTERS: A deadlocked parliament, or a deal with the kingmaker.",
             src="Sources: BBC · Straits Times",
             art="nz"),
    ]
    ly = 322
    lead_w = (x1 - x0 - 16) / 3
    art_h = 82
    for i, L in enumerate(leads):
        lx = x0 + i * (lead_w + 8)
        # art panel
        d.rectangle([lx, ly, lx + lead_w, ly + art_h], fill=L["col"])
        if L["art"] == "eu":
            import math
            cx, cy = lx + lead_w / 2, ly + art_h / 2
            for k in range(12):
                if k == 5:
                    continue
                a = math.radians(k * 30 - 90)
                sx, sy = cx + 30 * math.cos(a), cy + 26 * math.sin(a)
                d.ellipse([sx - 3, sy - 3, sx + 3, sy + 3], fill=(255, 215, 0))
            d.line([cx + 8, cy - 30, cx + 22, cy + 12], fill=RED, width=4)
            d.text((lx + 8, ly + art_h - 20), "NO DEAL", font=font(SANS_B, 16),
                   fill=(255, 255, 255))
        elif L["art"] == "ship":
            d.rectangle([lx, ly + 52, lx + lead_w, ly + art_h], fill=(10, 50, 70))
            d.polygon([(lx + 30, ly + 52), (lx + 55, ly + 52), (lx + 50, ly + 30),
                       (lx + 38, ly + 30)], fill=(200, 200, 200))
            d.rectangle([lx + 55, ly + 38, lx + 150, ly + 52], fill=(230, 230, 230))
            d.rectangle([lx + 150, ly + 44, lx + 175, ly + 52], fill=(230, 230, 230))
            d.polygon([(lx + 20, ly + 52), (lx + 200, ly + 52), (lx + 190, ly + 66),
                       (lx + 30, ly + 66)], fill=(60, 60, 60))
            d.polygon([(lx + 235, ly + 14), (lx + 250, ly + 38), (lx + 220, ly + 38)],
                      fill=(255, 60, 40))
            d.text((lx + 228, ly + 20), "!", font=font(SANS_B, 14), fill=(255, 255, 255))
            d.text((lx + 8, ly + 6), "STRAIT OF HORMUZ", font=font(SANS_B, 11),
                   fill=(255, 255, 255))
        else:
            d.rectangle([lx, ly + 58, lx + lead_w, ly + art_h], fill=(30, 90, 40))
            d.ellipse([lx + 30, ly + 12, lx + 110, ly + 58], fill=(230, 230, 220))
            d.rectangle([lx + 30, ly + 40, lx + 110, ly + 58], fill=(230, 230, 220))
            d.rectangle([lx + 150, ly + 30, lx + 200, ly + 58], fill=(230, 230, 220))
            d.text((lx + 150, ly + 8), "65–65", font=font(SANS_B, 20),
                   fill=(255, 255, 255))
            d.text((lx + 8, ly + 62), "WELLINGTON", font=font(SANS_B, 10),
                   fill=(255, 255, 255))
        hy = ly + art_h + 6
        hy = para(d, lx, hy, L["head"], font(SANS_B, 15), lead_w, leading=18, max_lines=3)
        hy = para(d, lx, hy + 3, L["deck"], font(SANS, 10), lead_w, leading=13, max_lines=3)
        hy = para(d, lx, hy + 3, L["why"], font(SANS_B, 9), lead_w, fill=RED,
                 leading=11, max_lines=2)
        d.text((lx, hy + 2), L["src"], font=font(SANS, 8), fill=GREY)

    # ---- twelve small cards, two rows of six ----
    cards = [
        ("N AMERICA", "COUNTERSUES", (139, 26, 26), "OpenAI countersues Apple over trade secrets", "C"),
        ("EUROPE", "VOTES SUNDAY", (31, 78, 121), "Spain votes Sunday; Sánchez defies the polls", "C"),
        ("MID EAST", "2 KILLED", (122, 106, 0), "Kuwait drone strike kills 2 Italians; Iran denies role", "C"),
        ("MID EAST", "MINED", (122, 106, 0), "Tankers hit by mines in Hormuz; oil nears $97", "C"),
        ("ASIA-PAC", "+17.6%", (46, 125, 50), "China stocks surge; chip index in record jump", "C"),
        ("EUROPE", "155", (31, 78, 121), "Russia fires 155 drones at Ukraine overnight", "C"),
        ("LATIN AM", "SCRAPPED", (181, 101, 29), "Venezuela to scrap law barring opposition", "C"),
        ("AFRICA", "16", (106, 61, 154), "UN warns famine risks rising; 16 hotspots", "C"),
        ("EUROPE", "HACKED", (31, 78, 121), "UK pensions dept hit by cyber incident", "C"),
        ("BUSINESS", "BANKRUPT", (68, 68, 68), "Norse Atlantic bankrupt; all flights cancelled", "C"),
        ("SPORT", "2–1", (124, 45, 18), "England beat Australia, lead T20 series 2–1", "C"),
        ("ASIA-PAC", "8 DEAD", (46, 125, 50), "Karachi building collapse toll rises to 8", "C"),
    ]
    cy = 532
    card_w = (x1 - x0 - 5 * 8) / 6
    card_h = 78
    for row in range(2):
        for col in range(6):
            region, chip, color, head, kind = cards[row * 6 + col]
            cx = x0 + col * (card_w + 8)
            cyy = cy + row * (card_h + 8)
            d.rectangle([cx, cyy, cx + card_w, cyy + 18], fill=color)
            d.text((cx + 4, cyy + 3), chip, font=font(SANS_B, 10), fill=(255, 255, 255))
            badge(d, cx + card_w - 18, cyy + 2, kind)
            para(d, cx + 2, cyy + 22, head, font(SANS_B, 11), card_w - 4,
                 leading=13, max_lines=3)
            d.text((cx + 2, cyy + card_h - 12), region, font=font(SANS_B, 8), fill=GREY)

    # ---- also briefs ----
    by = 694
    d.text((x0, by), "ALSO ON FRIDAY 27 NOVEMBER  ·  28 MORE, BY REGION",
           font=font(SANS_B, 12), fill=INK)
    d.line([x0, by + 16, x1, by + 16], fill=INK, width=1)
    briefs_l = [
        (16, "US backs Iraq president's oil-smuggling curb", "N"),
        (17, "Zelensky: Trump's 'my friend Putin' remark strange", "E"),
        (18, "Saudi coalition destroys 50 Houthi targets in Yemen", "M"),
        (19, "Iran denies Kuwait strike, offers joint probe", "M"),
        (20, "US urges Venezuela, Iraq to weigh leaving OPEC", "N"),
        (21, "Iraq closes unofficial border crossings", "M"),
        (22, "Armenia: Russian border guards to leave", "E"),
        (23, "Ethiopia warns Eritrea on arming hostile groups", "A"),
        (24, "Türkiye rejects EU Libya maritime ruling", "M"),
        (25, "Ukraine regrets Libya drone strikes; 2 officers dead", "A"),
        (26, "AFP hit by cyberattack, platform offline", "T"),
        (27, "Strobe Talbott, Clinton diplomat, dies at 80", "N"),
        (28, "Brent near $97; gold steadies near $3,565", "B"),
        (29, "Estonia scrambles NATO jets over drone alert", "E"),
    ]
    briefs_r = [
        (30, "Macron: €204bn budget cuts a 'strategic mistake'", "E"),
        (31, "Merz rejects budget plan, rules out new borrowing", "E"),
        (32, "Israel demolishes five Gaza City residential blocks", "M"),
        (33, "Iran: drone downed in south-east", "M"),
        (34, "Qatar GP: Antonelli fastest in first practice", "S"),
        (35, "Gukesh draws Game 3; title match level 1.5–1.5", "S"),
        (36, "Pakistan A beat Bangladesh A, reach final", "S"),
        (37, "India women thrash Malaysia 6–2 in hockey semi", "S"),
        (38, "NZ 246/5 on day one at Christchurch", "S"),
        (39, "FIFA confirms data stolen in cyberattack", "S"),
        (40, "Kuwait summons Iranian ambassador", "M"),
        (41, "Pakistan, Türkiye, Saudi advance defence talks", "P"),
        (42, "Eisenkot accuses Likud of stalling coalition talks", "M"),
        (43, "US Air Force Cloud One platform hacked", "T"),
    ]
    badge_col = {"N": (139, 26, 26), "E": (31, 78, 121), "M": (122, 106, 0),
                 "A": (106, 61, 154), "P": (46, 125, 50), "B": (68, 68, 68),
                 "T": (15, 118, 110), "S": (124, 45, 18)}
    mid = (x0 + x1) / 2
    for colx, lst in ((x0, briefs_l), (mid + 6, briefs_r)):
        yy = by + 22
        for num, txt, b in lst:
            d.text((colx, yy), "%d." % num, font=font(SANS_B, 10), fill=INK)
            d.ellipse([colx + 26, yy + 2, colx + 36, yy + 12], fill=badge_col[b])
            d.text((colx + 29, yy + 1), b, font=font(SANS_B, 8), fill=(255, 255, 255))
            para(d, colx + 40, yy, txt, font(SANS, 10),
                 (x1 - colx - 40) if colx == x0 else (x1 - colx - 40),
                 leading=12, max_lines=1)
            yy += 13

    # ---- bottom: map + date check ----
    my = 906
    map_w = 560
    d.text((x0, my), "WHERE IT HAPPENED  ·  PINS 1–15, DOTS = BRIEFS",
           font=font(SANS_B, 10), fill=INK)
    map_y = my + 14
    map_h = 62
    d.rectangle([x0, map_y, x0 + map_w, map_y + map_h], fill=(232, 226, 205))
    # rough continent blobs (equirectangular)
    def px(lon):
        return x0 + (lon + 180) / 360 * map_w
    def py(lat):
        return map_y + (90 - lat) / 180 * map_h
    land = (205, 190, 150)
    d.polygon([(px(-168), py(66)), (px(-140), py(70)), (px(-120), py(72)),
               (px(-95), py(70)), (px(-75), py(62)), (px(-60), py(47)),
               (px(-75), py(35)), (px(-95), py(30)), (px(-105), py(23)),
               (px(-120), py(32)), (px(-125), py(48)), (px(-150), py(60))],
              fill=land)
    d.polygon([(px(-80), py(10)), (px(-60), py(5)), (px(-45), py(-5)),
               (px(-35), py(-15)), (px(-45), py(-30)), (px(-60), py(-35)),
               (px(-70), py(-20)), (px(-75), py(-5))], fill=land)
    d.polygon([(px(-18), py(35)), (px(-10), py(37)), (px(0), py(36)),
               (px(10), py(37)), (px(20), py(32)), (px(30), py(36)),
               (px(35), py(30)), (px(28), py(12)), (px(20), py(5)),
               (px(12), py(-5)), (px(12), py(-18)), (px(18), py(-30)),
               (px(25), py(-33)), (px(32), py(-28)), (px(40), py(-18)),
               (px(42), py(-5)), (px(48), py(10)), (px(40), py(20)),
               (px(32), py(30)), (px(10), py(30)), (px(-5), py(35))],
              fill=land)
    d.polygon([(px(45), py(70)), (px(60), py(70)), (px(90), py(75)),
               (px(120), py(72)), (px(140), py(70)), (px(160), py(65)),
               (px(180), py(65)), (px(160), py(60)), (px(140), py(55)),
               (px(135), py(45)), (px(140), py(40)), (px(130), py(35)),
               (px(120), py(40)), (px(110), py(30)), (px(105), py(20)),
               (px(100), py(10)), (px(95), py(8)), (px(90), py(15)),
               (px(80), py(8)), (px(75), py(20)), (px(70), py(25)),
               (px(60), py(25)), (px(55), py(30)), (px(48), py(30)),
               (px(45), py(40)), (px(40), py(55)), (px(45), py(65))],
              fill=land)
    d.polygon([(px(113), py(-12)), (px(130), py(-12)), (px(145), py(-15)),
               (px(150), py(-25)), (px(145), py(-38)), (px(135), py(-35)),
               (px(125), py(-32)), (px(115), py(-22))], fill=land)
    pins = [(-0.1, 51.5, "1"), (23.5, 50.4, "6"), (-3.7, 40.4, "2"),
            (47.5, 29.0, "3"), (51.4, 25.3, "4"), (67.0, 24.9, "12"),
            (121.5, 31.2, "5"), (174.8, -41.3, "L3"), (-70.7, -33.4, "7"),
            (-74.0, 40.7, "N"), (-77.0, 38.9, "N"), (32.6, -25.9, "8"),
            (38.7, 9.0, "A"), (44.4, 33.3, "M"), (55.3, 25.2, "S")]
    for lon, lat, lab in pins:
        cx, cy = px(lon), py(lat)
        d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=RED)

    # date check box
    dx = x0 + map_w + 12
    dw = x1 - dx
    d.rectangle([dx, my, x1, 1000], outline=RED, width=2)
    d.text((dx + 6, my + 2), "DATE CHECK — HELD BACK ON PURPOSE",
           font=font(SANS_B, 10), fill=RED)
    checks = [
        "26 Nov  Gaza strikes kill 10 (led 26 Nov edition)",
        "26 Nov  Houthi strike on Jazan refinery kills 1",
        "26 Nov  Thanksgiving storm batters US East Coast",
        "26 Nov  DR Congo Ebola cases pass 12,000",
        "25 Nov  Egypt fuel tanker fire kills 31 in Cairo",
        "NOT YET:",
        "Spain votes Sun 29 Nov · Macy's parade Sat 28 Nov",
    ]
    yy = my + 18
    for ln in checks:
        fnt = font(SANS_B, 8) if ln == "NOT YET:" else font(SANS, 8)
        d.text((dx + 6, yy), ln, font=fnt, fill=INK)
        yy += 10

    # ---- footer ----
    fy = 1002
    d.text((x0, fy), "BADGES:  C = CONFIRMED (2+ outlets)  ·  R = REPORTED (single outlet)  ·  O = OFFICIAL (govt/company statement or official data).",
           font=font(SANS, 8), fill=GREY)
    d.text((x0, fy + 10), "All stories occurred or were first reported on 27 November 2026 (UTC). Illustrations are original drawings, not photographs.  ·  Compiled from wire services and press reports.  ·  news-image-20261127",
           font=font(SANS, 8), fill=GREY)

    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
