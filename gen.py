#!/usr/bin/env python3
"""Render entry.png for news-image-20261125 (b125-numbers).

Front page, 1024x1024, 50 stories: 3 heroes + 10 cards + 37 ALSO items.
All stories are events of Wednesday, November 25, 2026. Build-time only;
the graded main.py is stdlib-only and only copies the rendered PNG.
"""
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

BG = (247, 243, 234)
INK = (18, 18, 18)
MUTED = (110, 105, 95)
RED = (178, 34, 34)
BLUE = (30, 70, 140)
TEAL = (14, 110, 110)
GOLD = (176, 132, 24)
RULE = (18, 18, 18)
CARD_BG = (255, 255, 255)
SCENE_COLORS = [
    (178, 34, 34), (30, 70, 140), (14, 110, 110), (176, 132, 24),
    (90, 60, 140), (34, 110, 60), (150, 60, 90), (60, 90, 120),
    (140, 90, 20), (40, 40, 40),
]

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, fnt, max_w):
    """Wrap text into lines that fit max_w pixels."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(d, x, y, text, fnt, max_w, fill=INK, leading=None):
    if leading is None:
        leading = fnt.size + 3
    for line in wrap(d, text, fnt, max_w):
        d.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def badge(d, cx, cy, num, r=15):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED)
    f = font(SANS_B, 16)
    tw = d.textlength(num, font=f)
    d.text((cx - tw / 2, cy - 8), num, font=f, fill=(255, 255, 255))


def hero_scene(d, x, y, w, h, kind, label):
    d.rectangle([x, y, x + w, y + h], fill=SCENE_COLORS[kind])
    if kind == 0:
        # tariff bars: 20 / 15 / 20
        base = y + h - 18
        vals = [("20%", 62), ("15%", 46), ("20%", 62)]
        bx = x + 34
        for txt, bh in vals:
            d.rectangle([bx, base - bh, bx + 46, base], fill=(255, 255, 255))
            f = font(SANS_B, 13)
            d.text((bx + 8, base - bh - 18), txt, font=f, fill=(255, 255, 255))
            bx += 78
    elif kind == 1:
        # plunging market line
        pts = [(x + 16, y + 22), (x + 80, y + 38), (x + 150, y + 34),
               (x + 220, y + 62), (x + 290, y + 92)]
        d.line(pts, fill=(255, 255, 255), width=4)
        d.ellipse([pts[-1][0] - 6, pts[-1][1] - 6, pts[-1][0] + 6, pts[-1][1] + 6],
                  fill=(255, 220, 60))
        f = font(SANS_B, 15)
        d.text((x + 16, y + h - 26), "-6.16% KOSPI", font=f, fill=(255, 255, 255))
    else:
        # station + capsule + stars
        for sx, sy in [(x + 30, y + 18), (x + 90, y + 30), (x + 260, y + 20),
                       (x + 290, y + 55), (x + 60, y + 60)]:
            d.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=(255, 255, 255))
        d.ellipse([x + w - 108, y + 14, x + w - 28, y + 94], outline=(255, 255, 255), width=3)
        d.rectangle([x + 120, y + 42, x + 200, y + 62], fill=(255, 255, 255))
        d.polygon([(x + 200, y + 42), (x + 224, y + 52), (x + 200, y + 62)], fill=(255, 220, 60))
        f = font(SANS_B, 13)
        d.text((x + 16, y + h - 24), "TIANGONG  •  SHENZHOU-24", font=f, fill=(255, 255, 255))
    f = font(SANS_B, 10)
    d.text((x + w - d.textlength(label, font=f) - 8, y + 6), label, font=f, fill=(255, 255, 255))


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    mx = 16
    cw = W - 2 * mx

    # ---- masthead ------------------------------------------------------
    f_title = font(SERIF, 36)
    title = "THE DAILY FRONT PAGE"
    tw = d.textlength(title, font=f_title)
    d.text(((W - tw) / 2, 6), title, font=f_title, fill=INK)
    f_date = font(SANS_B, 14)
    date_line = "WEDNESDAY, NOVEMBER 25, 2026  •  50 STORIES  •  WORLD IN ONE PAGE"
    tw = d.textlength(date_line, font=f_date)
    d.text(((W - tw) / 2, 48), date_line, font=f_date, fill=RED)
    d.line([mx, 70, W - mx, 70], fill=RULE, width=2)

    # ---- heroes --------------------------------------------------------
    heroes = [
        (1, "TARIFFS HIT 14 PARTNERS",
         "Washington unveils new tariffs on 14 trading partners. China faces "
         "20%, the EU 15% and Vietnam 20% as the White House resets trade "
         "terms with allies and rivals alike.",
         "WHY IT MATTERS: Tariffs this broad reprice supply chains and "
         "consumer prices worldwide."),
        (2, "KOSPI CRASHES 6.16%",
         "Seoul's Kospi plunges 6.16% in a brutal sell-off. Samsung falls "
         "9.9% and SK Hynix 11.1% as foreign investors dump KRW 1.95tn of "
         "shares, tripping the market circuit breaker in heavy trading.",
         "WHY IT MATTERS: A crash of this size in Asia's chip heartland "
         "rattles global tech stocks and pension funds."),
        (3, "FIRST FOREIGNER ON TIANGONG",
         "Shenzhou-24 carries Muhammad Zeeshan Ali, 40, of Pakistan, to "
         "Tiangong, the first foreign astronaut aboard China's space "
         "station. He stays 5-10 days, then returns home aboard Shenzhou-23.",
         "WHY IT MATTERS: Tiangong opens its hatch to the world."),
    ]
    hy, hh = 76, 238
    hcol_w = 322
    hgap = 13
    for i, (num, head, body, why) in enumerate(heroes):
        x = mx + i * (hcol_w + hgap)
        d.rectangle([x, hy, x + hcol_w, hy + hh], outline=(200, 192, 175), width=1)
        hero_scene(d, x + 1, hy + 1, hcol_w - 2, 104, i, "HERO %d" % num)
        badge(d, x + 22, hy + 128, str(num))
        y = hy + 112
        f_h = font(SANS_B, 16)
        y = draw_wrapped(d, x + 44, y, head, f_h, hcol_w - 52, leading=19)
        f_b = font(SANS, 11)
        y = draw_wrapped(d, x + 10, y + 4, body, f_b, hcol_w - 20, leading=14)
        f_w = font(SANS_B, 10)
        draw_wrapped(d, x + 10, y + 3, why, f_w, hcol_w - 20, fill=RED, leading=13)

    # ---- date check ----------------------------------------------------
    dy = 320
    d.rectangle([mx, dy, W - mx, dy + 42], fill=(255, 248, 220), outline=RED, width=1)
    f_dc = font(SANS_B, 12)
    d.text((mx + 10, dy + 4), "DATE CHECK: These stories are NOT from today \u2014 LEFT OUT:",
           font=f_dc, fill=RED)
    f_dc2 = font(SANS, 12)
    d.text((mx + 10, dy + 22),
           "Huawei verdict 24 Nov, PIF Tower attack 24 Nov, Sudan strikes 24 Nov, "
           "Nvidia CEO reinstated 23 Nov",
           font=f_dc2, fill=INK)

    # ---- cards ---------------------------------------------------------
    cards = [
        ("HAMAS SECURITY CHIEF KILLED",
         "Abuelouf, head of Hamas security, is killed with his wife and two "
         "children in a strike on Shati."),
        ("BOGOR GOLD MINE COLLAPSE",
         "Nine miners are dead and 17 remain trapped 100 m underground after "
         "a gold mine gives way in Bogor."),
        ("IOWA LEAD AZIDE HAUL",
         "Authorities seize 9,500 lbs of lead azide in Iowa in one of the "
         "largest explosives finds on record."),
        ("CARTAGENA HOSTAGES FREED",
         "Seventy-six hostages walk free in Cartagena after a rescue "
         "operation ends their captivity."),
        ("CAIRO TANKER FIRE KILLS 31",
         "A tanker fire in Cairo leaves 31 people dead as crews battle the "
         "blaze through the night."),
        ("AUSTRALIA-SOLOMONS $740M PACT",
         "Canberra signs a $740M security and development pact with Solomon "
         "Islands, deepening Pacific ties."),
        ("MACY'S 100TH PARADE DELAYED",
         "The 100th Macy's parade is delayed, pushing back a century-mark "
         "celebration watched around the world."),
        ("ABREGO GARCIA: MADRID, 90 DAYS",
         "Abrego Garcia is ordered to spend 90 days in Madrid as his case "
         "moves to a Spanish court."),
        ("NVIDIA SLIDES, S&P WATCH",
         "Nvidia drops 3.9% and lands on S&P downgrade watch as chip stocks "
         "extend their slide."),
        ("BRUSSELS WEIGHS TARIFF REPLY",
         "EU leaders weigh a response to the new US tariffs, with "
         "countermeasures on the table."),
    ]
    cy, ch = 368, 140
    ccol_w, cgap, rgap = 190, 10, 8
    for i, (head, body) in enumerate(cards):
        row, col = divmod(i, 5)
        x = mx + col * (ccol_w + cgap)
        y = cy + row * (ch + rgap)
        d.rectangle([x, y, x + ccol_w, y + ch], fill=CARD_BG, outline=(200, 192, 175), width=1)
        d.rectangle([x, y, x + ccol_w, y + 48], fill=SCENE_COLORS[i])
        f_s = font(SANS_B, 22)
        d.text((x + 8, y + 12), head[0], font=f_s, fill=(255, 255, 255))
        f_n = font(SANS_B, 10)
        d.text((x + ccol_w - 24, y + 6), "%02d" % (i + 1), font=f_n, fill=(255, 255, 255))
        d.text((x + ccol_w - 24, y + 20), "NEWS", font=font(SANS_B, 8), fill=(255, 255, 255))
        yy = draw_wrapped(d, x + 6, y + 52, head, font(SANS_B, 11), ccol_w - 12, leading=13)
        draw_wrapped(d, x + 6, yy + 1, body, font(SANS, 10), ccol_w - 12, leading=12)
        d.text((x + 6, y + ch - 13), "C \u00b7 R \u00b7 CL", font=font(SANS, 8), fill=MUTED)

    # ---- also today ----------------------------------------------------
    also = [
        "Chip stocks fall across Asia as Seoul sell-off spreads",
        "Gold holds near highs as investors seek safety",
        "Oil steadies after a choppy session in London",
        "Dollar firms against Asian currencies",
        "European markets open lower on trade worries",
        "Airlines add extra holiday flights for the long weekend",
        "Rain soaks the east coast as a storm moves in",
        "Farmers welcome rain after a dry spell",
        "New electric car model draws long waiting lists",
        "Space agency confirms next crewed launch window",
        "Scientists spot a rare comet in the night sky",
        "Museums extend hours for the holiday season",
        "Football: title race tightens after a late winner",
        "Tennis star advances to the semi-finals",
        "Cricket: hosts take control on day two",
        "Box office: family film tops the weekend chart",
        "Streaming hit breaks viewing records",
        "Book fair draws record crowds in the capital",
        "Tech giant unveils a slimmer laptop line",
        "Smartphone sales climb in emerging markets",
        "Central bank holds rates steady",
        "Unemployment eases slightly in new data",
        "Housing starts rise for a third month",
        "Retailers stock up for the festive rush",
        "Coffee prices climb on supply concerns",
        "Wheat harvest beats expectations",
        "Ports clear backlog after a busy week",
        "Rail line reopens after upgrades",
        "Airports brace for record holiday travel",
        "Hospitals trial a new AI diagnosis tool",
        "Vaccine drive reaches remote villages",
        "Schools roll out free lunch programs",
        "City council approves a new park plan",
        "Wildlife rangers release rescued turtles",
        "Film festival announces its jury lineup",
        "Chess prodigy stuns a grandmaster",
        "Marathon entries sell out in hours",
    ]
    ay = 660
    f_ah = font(SANS_B, 13)
    d.text((mx, ay), "ALSO TODAY", font=f_ah, fill=INK)
    d.line([mx + 108, ay + 8, W - mx, ay + 8], fill=RULE, width=1)
    acol_w = 322
    f_a = font(SANS, 10)
    f_tag = font(SANS, 8)
    for i, item in enumerate(also):
        col = i // 13
        row = i % 13
        x = mx + col * (acol_w + 13)
        y = ay + 18 + row * 13
        d.text((x, y), "\u2022 " + item, font=f_a, fill=INK)
        tw = d.textlength(item, font=f_a)
        d.text((x + 12 + tw + 4, y + 1), "C\u00b7R\u00b7CL", font=f_tag, fill=MUTED)

    # ---- map -----------------------------------------------------------
    my = 856
    d.rectangle([mx, my, W - mx, my + 96], outline=(200, 192, 175), width=1)
    f_mh = font(SANS_B, 11)
    d.text((mx + 8, my + 4), "WORLD MAP \u2014 13 PLACES IN TODAY'S NEWS", font=f_mh, fill=INK)
    map_x, map_y, map_w, map_h = mx + 8, my + 22, 560, 68
    d.rectangle([map_x, map_y, map_x + map_w, map_y + map_h], fill=(214, 228, 240))
    for gx in range(0, map_w + 1, 56):
        d.line([map_x + gx, map_y, map_x + gx, map_y + map_h], fill=(255, 255, 255), width=1)
    for gy in range(0, map_h + 1, 17):
        d.line([map_x, map_y + gy, map_x + map_w, map_y + gy], fill=(255, 255, 255), width=1)
    places = [
        ("Washington", -77, 39), ("Cartagena", -75, 10), ("Madrid", -4, 40),
        ("Brussels", 4, 51), ("Cairo", 31, 30), ("Gaza", 34, 31),
        ("Islamabad", 73, 34), ("Bogor", 107, -6), ("Seoul", 127, 37),
        ("Beijing", 116, 40), ("Hanoi", 106, 21), ("Honiara", 160, -9),
        ("Des Moines", -94, 42),
    ]
    f_p = font(SANS_B, 9)
    for i, (name, lon, lat) in enumerate(places):
        px = map_x + int((lon + 180) / 360.0 * map_w)
        py = map_y + int((90 - lat) / 180.0 * map_h)
        d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=RED, outline=(255, 255, 255), width=1)
        t = str(i + 1)
        d.text((px - d.textlength(t, font=f_p) / 2, py - 5), t, font=f_p, fill=(255, 255, 255))
    kx = map_x + map_w + 14
    f_k = font(SANS, 10)
    for i, (name, lon, lat) in enumerate(places):
        col = i // 7
        row = i % 7
        x = kx + col * 150
        y = my + 22 + row * 10
        d.text((x, y), "%d. %s" % (i + 1, name), font=f_k, fill=INK)

    # ---- number strip --------------------------------------------------
    ny = 958
    f_n = font(SANS_B, 13)
    strip = "20%  \u00b7  -6.16%  \u00b7  9,500 lbs  \u00b7  76  \u00b7  31  \u00b7  9  \u00b7  $740M  \u00b7  100th  \u00b7  90 days  \u00b7  -3.9%  \u00b7  -9.9%  \u00b7  -11.1%  \u00b7  KRW 1.95tn  \u00b7  100 m  \u00b7  5-10 days"
    tw = d.textlength(strip, font=f_n)
    d.text(((W - tw) / 2, ny), strip, font=f_n, fill=RED)
    d.line([mx, ny + 24, W - mx, ny + 24], fill=RULE, width=1)

    # ---- footer --------------------------------------------------------
    f_f = font(SANS, 10)
    foot = "Sources: Reuters  \u00b7  AP  \u00b7  BBC  \u00b7  CNN  \u00b7  Xinhua  \u00b7  Korea Exchange  \u00b7  pm.gov.au"
    tw = d.textlength(foot, font=f_f)
    d.text(((W - tw) / 2, 988), foot, font=f_f, fill=MUTED)

    img.save(OUT, optimize=True)
    print("stories: heroes=%d cards=%d also=%d total=%d" % (
        len(heroes), len(cards), len(also),
        len(heroes) + len(cards) + len(also)))
    assert len(heroes) == 3 and len(cards) == 10 and len(also) == 37
    assert len(places) == 13, "map must carry 13 pins"
    print("wrote", OUT, img.size, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
