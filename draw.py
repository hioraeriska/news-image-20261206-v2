#!/usr/bin/env python3
"""Render the news-image-20261206 v2 front page into assets/entry.png.

Draws a cream broadsheet: dark masthead with a huge serif date, a labelled
stat strip, three hero stories with literal generated scenes, a 6-point UTC
timeline, seven illustrated secondary stories, a numbered world map, an
"ALSO ON SUNDAY" brief column and a DATE CHECK / LEFT OUT footer. Every
story was verified from the web on 6 Dec 2026; nothing is marked CLAIM.
Run: python3 draw.py  (writes assets/entry.png, 1024x1024, <= 1 MiB)
"""

import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")
OUT = os.path.join(ASSETS, "entry.png")

W, H = 1024, 1024
CREAM = (245, 239, 224)
PAPER = (250, 246, 235)
NAVY = (22, 40, 63)
NAVY2 = (30, 55, 85)
GOLD = (201, 162, 39)
GOLD_LT = (226, 196, 110)
RED = (178, 34, 34)
INK = (28, 28, 28)
GREY = (96, 96, 96)
GREEN = (34, 120, 60)
SAGE = (122, 140, 110)
SEA = (70, 110, 140)


def font(name, size):
    paths = {
        "serif_b": "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
        "serif": "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
        "sans_b": "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "sans": "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    }
    try:
        return ImageFont.truetype(paths[name], size)
    except Exception:
        return ImageFont.load_default()


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def cover(im, tw, th):
    """Centre-crop im to fill tw x th, then resize."""
    w, h = im.size
    target = tw / th
    if w / h > target:
        nw = int(h * target)
        x0 = (w - nw) // 2
        im = im.crop((x0, 0, x0 + nw, h))
    else:
        nh = int(w / target)
        y0 = (h - nh) // 2
        im = im.crop((0, y0, w, y0 + nh))
    return im.resize((tw, th), Image.LANCZOS)


def band(im, tw, th, centre=0.5):
    """Crop a horizontal band of im (full width) centred at fraction."""
    w, h = im.size
    nh = int(w * th / tw)
    cy = int(h * centre)
    y0 = max(0, min(h - nh, cy - nh // 2))
    return im.crop((0, y0, w, y0 + nh)).resize((tw, th), Image.LANCZOS)


def split_grid(path):
    """Split a 2x2 grid image into its four square tiles."""
    im = Image.open(path).convert("RGB")
    w, h = im.size
    # panels sit inside a white outer border with thin white gutters
    m = int(w * 0.025)
    g = int(w * 0.012)
    side = (w - 2 * m - g) // 2
    tl = im.crop((m, m, m + side, m + side))
    tr = im.crop((m + side + g, m, m + side + g + side, m + side))
    bl = im.crop((m, m + side + g, m + side, m + side + g + side))
    br = im.crop((m + side + g, m + side + g,
                  m + side + g + side, m + side + g + side))
    return {"f16": tl, "gambia": tr, "f1": bl, "mehndi": br}


def scene_papua(tw, th):
    """A street in Papua: houses, smoke plumes, figures fleeing."""
    im = Image.new("RGB", (tw, th), (232, 220, 196))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, tw, int(th * 0.42)], fill=(168, 178, 190))
    d.ellipse([tw * 0.78, 6, tw * 0.92, 20], fill=(240, 226, 170))
    for cx, cy, r in [(0.18, 0.30, 16), (0.30, 0.22, 22), (0.55, 0.26, 19),
                      (0.72, 0.32, 14)]:
        x, y = int(tw * cx), int(th * cy)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(90, 90, 92))
        d.ellipse([x - r // 2, y - r, x + r // 2, y + r // 2],
                  fill=(120, 120, 122))
    d.rectangle([0, int(th * 0.62), tw, th], fill=(120, 96, 70))
    for bx, bw in [(0.05, 0.20), (0.32, 0.24), (0.62, 0.22), (0.85, 0.13)]:
        x0 = int(tw * bx)
        wdt = int(tw * bw)
        d.rectangle([x0, int(th * 0.48), x0 + wdt, int(th * 0.66)],
                    fill=(146, 96, 66))
        d.polygon([(x0 - 6, int(th * 0.48)), (x0 + wdt // 2, int(th * 0.36)),
                   (x0 + wdt + 6, int(th * 0.48))], fill=(96, 52, 40))
        d.rectangle([x0 + wdt // 2 - 4, int(th * 0.56), x0 + wdt // 2 + 4,
                     int(th * 0.66)], fill=(60, 40, 28))
    for fx in (0.12, 0.45, 0.78):
        x = int(tw * fx)
        y = int(th * 0.86)
        d.ellipse([x - 4, y - 12, x + 4, y - 4], fill=(40, 40, 40))
        d.rectangle([x - 3, y - 4, x + 3, y + 8], fill=(178, 34, 34))
    d.rectangle([0, int(th * 0.42), tw, int(th * 0.46)], fill=(214, 130, 60))
    return im


def scene_waltz(tw, th):
    """A White House briefing-room podium with microphones and flags."""
    im = Image.new("RGB", (tw, th), (214, 224, 232))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, tw, th], fill=(196, 210, 224))
    d.rectangle([int(tw * 0.06), 8, int(tw * 0.20), int(th * 0.55)],
                fill=(22, 40, 63))
    d.rectangle([int(tw * 0.10), 12, int(tw * 0.16), int(th * 0.30)],
                fill=(240, 240, 240))
    for i in range(7):
        d.rectangle([int(tw * 0.105), 16 + i * 7, int(tw * 0.155), 20 + i * 7],
                    fill=(178, 34, 34) if i % 2 == 0 else (240, 240, 240))
    d.rectangle([int(tw * 0.80), 8, int(tw * 0.94), int(th * 0.55)],
                fill=(22, 40, 63))
    d.ellipse([int(tw * 0.83), 14, int(tw * 0.91), int(th * 0.30)],
              outline=(201, 162, 39), width=3)
    d.ellipse([int(tw * 0.855), int(th * 0.12), int(tw * 0.885),
               int(th * 0.22)], fill=(201, 162, 39))
    d.rectangle([int(tw * 0.38), int(th * 0.52), int(tw * 0.62), th],
                fill=(30, 55, 85))
    d.rectangle([int(tw * 0.36), int(th * 0.48), int(tw * 0.64),
                 int(th * 0.54)], fill=(22, 40, 63))
    d.ellipse([int(tw * 0.465), int(th * 0.56), int(tw * 0.535),
               int(th * 0.72)], outline=(201, 162, 39), width=3)
    for mx, ang in [(0.44, -25), (0.56, 25)]:
        x = int(tw * mx)
        d.line([x, int(th * 0.50), x + (8 if ang > 0 else -8),
                int(th * 0.40)], fill=(20, 20, 20), width=3)
        d.ellipse([x - 6, int(th * 0.36), x + 6, int(th * 0.44)],
                  fill=(20, 20, 20))
    d.rectangle([0, int(th * 0.92), tw, th], fill=(120, 96, 70))
    return im


def scene_gaza(tw, th):
    """A swamped tent camp: white tents half-submerged, rain, grey sky."""
    im = Image.new("RGB", (tw, th), (190, 198, 204))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, tw, int(th * 0.38)], fill=(150, 158, 166))
    for rx in range(0, tw, 18):
        d.line([rx, 0, rx - 6, int(th * 0.30)], fill=(130, 140, 150), width=2)
    for tx, ts in [(0.08, 0.22), (0.36, 0.26), (0.66, 0.24), (0.88, 0.12)]:
        x0 = int(tw * tx)
        wdt = int(tw * ts)
        d.polygon([(x0, int(th * 0.72)), (x0 + wdt // 2, int(th * 0.44)),
                   (x0 + wdt, int(th * 0.72))], fill=(238, 236, 228))
        d.line([(x0, int(th * 0.72)), (x0 + wdt // 2, int(th * 0.44)),
                (x0 + wdt, int(th * 0.72))], fill=(120, 118, 108), width=2)
        d.rectangle([x0 + wdt // 2 - 5, int(th * 0.62), x0 + wdt // 2 + 5,
                     int(th * 0.72)], fill=(90, 80, 66))
    d.rectangle([0, int(th * 0.70), tw, th], fill=(70, 110, 140))
    for wx in range(6, tw, 34):
        d.arc([wx, int(th * 0.76), wx + 26, int(th * 0.88)], 0, 180,
              fill=(200, 220, 235), width=2)
    d.ellipse([int(tw * 0.30), int(th * 0.78), int(tw * 0.34),
               int(th * 0.84)], fill=(240, 226, 170))
    return im


def world_map(tw, th):
    """A coarse world map (equirectangular) with numbered story dots."""
    im = Image.new("RGB", (tw, th), PAPER)
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, tw - 1, th - 1], outline=(150, 140, 110), width=2)

    def pt(lon, lat):
        x = (lon + 180.0) / 360.0 * tw
        y = (90.0 - lat) / 180.0 * th
        return (x, y)

    continents = [
        [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73),
         (-65, 60), (-55, 47), (-70, 42), (-80, 32), (-90, 21),
         (-105, 20), (-120, 34), (-140, 60), (-168, 66)],
        [(-80, 10), (-60, 5), (-35, -5), (-40, -20), (-55, -35),
         (-70, -55), (-75, -40), (-80, -20), (-80, 10)],
        [(-10, 36), (0, 44), (10, 45), (20, 55), (30, 60), (30, 70),
         (10, 70), (0, 60), (-10, 50), (-10, 36)],
        [(-17, 15), (-10, 30), (10, 37), (30, 32), (35, 28), (40, 10),
         (50, 10), (40, -10), (35, -25), (20, -35), (12, -18), (8, 4),
         (-8, 4), (-17, 15)],
        [(30, 70), (60, 70), (90, 75), (120, 73), (150, 70), (170, 66),
         (160, 60), (140, 40), (120, 20), (100, 10), (90, 20), (80, 8),
         (70, 20), (60, 25), (45, 30), (35, 35), (30, 45), (30, 70)],
        [(113, -22), (122, -14), (132, -12), (142, -11), (150, -22),
         (150, -37), (140, -38), (130, -32), (115, -35), (113, -22)],
    ]
    for poly in continents:
        d.polygon([pt(lon, lat) for lon, lat in poly], fill=SAGE,
                  outline=(90, 105, 80))
    dots = [(1, -100, 35), (2, 62, 29), (3, 118, 26), (4, 58, 22),
            (5, -16, 13), (6, 141, -4), (7, 54, 24), (8, 78, 21),
            (9, -77, 39), (10, 34, 31)]
    fnum = font("sans_b", 11)
    for num, lon, lat in dots:
        x, y = pt(lon, lat)
        r = 8
        d.ellipse([x - r, y - r, x + r, y + r], fill=RED,
                  outline=(255, 255, 255), width=1)
        twd = d.textlength(str(num), font=fnum)
        d.text((x - twd / 2, y - 6), str(num), font=fnum,
               fill=(255, 255, 255))
    return im


HEROES = [
    {"img": "media-generation-hero-forthood-0-4cfd3bb6-d7fb-46d7-82d7-8697d0d8e105.png",
     "kick": "HERO 1 · USA",
     "head": "FIRST MILITARY EXECUTION IN 65 YEARS",
     "body": "Nidal Hasan executed by firing squad at Fort Hood — first since 1961.",
     "src": "Reuters / AP", "pill": "OFFICIAL"},
    {"img": "media-generation-hero-rekodiq-0-00ac4fa2-baac-46e5-a5d7-1ff602cfb426.png",
     "kick": "HERO 2 · PAKISTAN",
     "head": "SIEGE AT THE GOLD MINE",
     "body": "Reko Diq mine stormed: 8 killed, hostages taken; army moves in.",
     "src": "AP / Pakistan govt", "pill": "OFFICIAL"},
    {"img": "media-generation-hero-tunnel-0-60420f03-605e-4a74-956e-28a285a4ed29.png",
     "kick": "HERO 3 · CHINA",
     "head": "26 DIE IN TUNNEL FIRE",
     "body": "Truck tyre fire traps drivers in Jikeng tunnel, Fujian: 26 killed.",
     "src": "Xinhua / AP", "pill": "OFFICIAL"},
]

SECONDARY = [
    {"key": "f16", "head": "F-16 DOWN OFF OMAN",
     "body": "US jet crashes off Oman; pilot rescued by a drone boat.",
     "src": "CENTCOM / WSJ"},
    {"key": "gambia", "head": "GAMBIA: BARROW AHEAD",
     "body": "Results due today; Barrow seeks a third term.",
     "src": "The Gauge"},
    {"key": "f1", "head": "F1 FINALE TODAY",
     "body": "Hadjar on pole for a maiden win in Abu Dhabi.",
     "src": "Sky Sports"},
    {"key": "mehndi", "head": "MEHNDI JOINS UNESCO",
     "body": "India's henna joins UNESCO's heritage list.",
     "src": "UNESCO"},
    {"key": "papua", "head": "PAPUA RIOTS KILL 62+",
     "body": "62+ dead, 11,100 flee in independence unrest.",
     "src": "The Gauge"},
    {"key": "waltz", "head": "WALTZ TAKES PODIUM",
     "body": "Trump names Waltz to the podium from 1 January.",
     "src": "Truth Social"},
    {"key": "gaza", "head": "GAZA TENTS SWAMPED",
     "body": "Rain swamps tent camps; families wade through water.",
     "src": "Mins News"},
]

BRIEFS = [
    ("Saudi intercepts Houthi drones over Riyadh", "Arab News"),
    ("Eisenkot deadline to form Israeli govt", "Arab News"),
    ("al-Sharaa: Syria awaits new Israeli govt", "Arab News"),
    ("Hezbollah protests block Beirut roads, day 5", "Arab News"),
    ("Zelensky: 4 killed in Russian assault", "The Gauge"),
    ("Machado convoy attacked in Venezuela", "The Gauge"),
    ("Ireland qualify for 2027 Women's World Cup", "The Gauge"),
    ("OpenAI + Anthropic flag crypto flaws to NSA", "Mins News"),
]

TIMELINE = [
    ("00:14", "Barrow wins Banjul"),
    ("03:00", "Barrow leads 49%"),
    ("03:56", "Missile downed"),
    ("13:00", "F1 finale"),
    ("17:00", "Playoff field set"),
    ("MIDNIGHT", "Eisenkot deadline"),
]

STATS = [
    ("26", "dead in Fujian fire", "¹"),
    ("8", "killed at Reko Diq", "²"),
    ("62+", "killed in Papua riots", "³"),
    ("4", "killed in Ukraine strike", "⁴"),
    ("11,100+", "fled homes in Papua", "³"),
    ("2", "Australians held hostage", "²"),
]


def compose():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.rectangle([0, 0, W, 118], fill=NAVY)
    d.rectangle([0, 118, W, 122], fill=GOLD)
    f_gold = font("sans_b", 20)
    t = "THE WORLD IN ONE DAY"
    d.text(((W - d.textlength(t, font=f_gold)) / 2, 14), t, font=f_gold,
           fill=GOLD_LT)
    f_date = font("serif_b", 54)
    t = "SUNDAY 6 DECEMBER 2026"
    d.text(((W - d.textlength(t, font=f_date)) / 2, 40), t, font=f_date,
           fill=(255, 255, 255))
    f_sub = font("sans", 17)
    t = "18 STORIES  ·  7 REGIONS  ·  REPORTED 6 DEC 2026"
    d.text(((W - d.textlength(t, font=f_sub)) / 2, 96), t, font=f_sub,
           fill=(200, 210, 225))

    # ---- stat strip: SUNDAY IN NUMBERS (labelled, superscripted) ----
    f_lab = font("sans_b", 19)
    d.text((18, 130), "SUNDAY IN NUMBERS", font=f_lab, fill=RED)
    f_src = font("sans", 13)
    t = "¹Xinhua   ²AP   ³The Gauge   ⁴Kyiv"
    d.text((W - 18 - d.textlength(t, font=f_src), 133), t, font=f_src,
           fill=GREY)
    f_num = font("sans_b", 32)
    f_slab = font("sans", 14)
    cell_w = 164
    for i, (num, lab, sup) in enumerate(STATS):
        x = 18 + i * cell_w
        d.text((x, 152), num, font=f_num, fill=NAVY)
        sw = d.textlength(sup, font=font("sans_b", 16))
        d.text((x + d.textlength(num, font=f_num) + 2, 152), sup,
               font=font("sans_b", 16), fill=RED)
        for j, ln in enumerate(lab.split("\n")):
            d.text((x, 186 + j * 16), ln, font=f_slab, fill=INK)
        if i < 5:
            d.line([x + cell_w - 8, 152, x + cell_w - 8, 214],
                   fill=(200, 190, 160), width=1)

    # ---- DATE CHECK bar ----
    d.rectangle([18, 210, W - 18, 232], outline=GREEN, width=2)
    f_dc = font("sans", 16)
    t = ("DATE CHECK — Sunday 6 December 2026: the weekend's biggest "
         "stories, reported today.")
    d.text((28, 216), t, font=f_dc, fill=(20, 80, 40))

    # ---- heroes ----
    tiles = split_grid(os.path.join(
        ASSETS,
        "media-generation-grid-secondary-0-28a4a27f-fb98-492d-a838-ec29fc5bfeff.png"))
    hero_y, hero_h, hero_img_h = 240, 260, 110
    card_w, gap = 322, 10
    for i, h in enumerate(HEROES):
        x = 18 + i * (card_w + gap)
        im = Image.open(os.path.join(ASSETS, h["img"])).convert("RGB")
        img.paste(cover(im, card_w, hero_img_h), (x, hero_y))
        d.rectangle([x, hero_y + hero_img_h, x + card_w,
                     hero_y + hero_img_h + 3], fill=GOLD)
        y = hero_y + hero_img_h + 10
        d.text((x, y), h["kick"], font=font("sans_b", 14), fill=RED)
        y += 20
        f_head = font("sans_b", 23)
        for ln in wrap(d, h["head"], f_head, card_w):
            d.text((x, y), ln, font=f_head, fill=NAVY)
            y += 27
        f_body = font("sans", 16)
        for ln in wrap(d, h["body"], f_body, card_w):
            d.text((x, y), ln, font=f_body, fill=INK)
            y += 21
        f_src2 = font("sans", 14)
        d.text((x, hero_y + hero_h - 20), h["src"], font=f_src2, fill=GREY)
        pill = h["pill"]
        pw = d.textlength(pill, font=font("sans_b", 13)) + 14
        d.rounded_rectangle([x + card_w - pw, hero_y + hero_h - 22,
                             x + card_w, hero_y + hero_h - 2],
                            radius=8, fill=GREEN)
        d.text((x + card_w - pw + 7, hero_y + hero_h - 20), pill,
               font=font("sans_b", 13), fill=(255, 255, 255))

    # ---- timeline (6 points, UTC) ----
    line_y = 530
    d.line([180, line_y, 940, line_y], fill=NAVY, width=2)
    d.text((18, line_y - 8), "TIMELINE (UTC)", font=font("sans_b", 16),
           fill=RED)
    f_tt = font("sans_b", 15)
    f_te = font("sans", 13)
    for i, (tm, ev) in enumerate(TIMELINE):
        cx = 180 + i * (760 / 5)
        d.ellipse([cx - 5, line_y - 5, cx + 5, line_y + 5], fill=RED,
                  outline=(255, 255, 255), width=2)
        twd = d.textlength(tm, font=f_tt)
        d.text((cx - twd / 2, line_y - 24), tm, font=f_tt, fill=NAVY)
        for j, ln in enumerate(ev.split("\n")):
            twd = d.textlength(ln, font=f_te)
            d.text((cx - twd / 2, line_y + 10 + j * 16), ln, font=f_te,
                   fill=INK)

    # ---- secondary: 7 stories in pictures ----
    sy = 560
    d.text((18, sy), "MORE FROM THE DAY — 7 STORIES IN PICTURES",
           font=font("sans_b", 19), fill=NAVY)
    sec_y0, sec_img_h = 584, 76
    sec_card_w = 238
    centres = {"f16": 0.42, "gambia": 0.50, "f1": 0.68, "mehndi": 0.50}
    for row in range(2):
        for col in range(4):
            idx = row * 4 + col
            x = 18 + col * (sec_card_w + 10)
            y = sec_y0 + row * 154
            if idx == 7:
                # world map card in the last slot of row 2
                mp = world_map(sec_card_w, sec_img_h)
                img.paste(mp, (x, y))
                d.text((x, y + sec_img_h + 6), "WHERE IT HAPPENED",
                       font=font("sans_b", 15), fill=RED)
                d.text((x, y + sec_img_h + 24),
                       "Numbered stories on the map.",
                       font=font("sans", 13), fill=GREY)
                continue
            s = SECONDARY[idx]
            if s["key"] in tiles:
                tile = tiles[s["key"]]
                im = band(tile, sec_card_w, sec_img_h,
                          centres[s["key"]])
            elif s["key"] == "papua":
                im = scene_papua(sec_card_w, sec_img_h)
            elif s["key"] == "waltz":
                im = scene_waltz(sec_card_w, sec_img_h)
            else:
                im = scene_gaza(sec_card_w, sec_img_h)
            img.paste(im, (x, y))
            d.rectangle([x, y + sec_img_h, x + sec_card_w,
                         y + sec_img_h + 2], fill=GOLD)
            yy = y + sec_img_h + 7
            f_sh = font("sans_b", 16)
            for ln in wrap(d, s["head"], f_sh, sec_card_w):
                d.text((x, yy), ln, font=f_sh, fill=NAVY)
                yy += 20
            f_sb = font("sans", 14)
            for ln in wrap(d, s["body"], f_sb, sec_card_w):
                d.text((x, yy), ln, font=f_sb, fill=INK)
                yy += 17
            d.text((x, y + 140), s["src"], font=font("sans", 12),
                   fill=GREY)

    # ---- ALSO ON SUNDAY briefs ----
    by = 898
    d.text((18, by), "ALSO ON SUNDAY", font=font("sans_b", 18), fill=RED)
    f_bf = font("sans", 13)
    col_w = 484
    for i, (txt, src) in enumerate(BRIEFS):
        col = i // 4
        row = i % 4
        x = 18 + col * (col_w + 10)
        yy = by + 24 + row * 16
        d.text((x, yy), "•", font=f_bf, fill=RED)
        line = txt + " — " + src
        for ln in wrap(d, line, f_bf, col_w - 14):
            d.text((x + 12, yy), ln, font=f_bf, fill=INK)
            yy += 18

    # ---- footer: LEFT OUT + sources + editor's note ----
    fy = 990
    d.line([18, fy, W - 18, fy], fill=(200, 190, 160), width=1)
    f_ft = font("sans", 13)
    t = ("LEFT OUT — NOT 6 DEC:  Chelsea 3–0 Liverpool (5 Dec)  ·  "
         "US jobs −6,000 (5 Dec)  ·  Indiana 31–21 UCLA (5 Dec)")
    d.text((18, fy + 6), t, font=f_ft, fill=RED)
    t = ("Sources: Reuters · AP · Xinhua · BBC · SCMP · WSJ · USGS · "
         "Copernicus · UNESCO · The Gauge · Arab News. "
         "Scenes are drawings. Times UTC.")
    for j, ln in enumerate(wrap(d, t, f_ft, W - 36)):
        d.text((18, fy + 20 + j * 15), ln, font=f_ft, fill=GREY)

    return img


def main():
    img = compose()
    img.save(OUT, "PNG", optimize=True)
    size = os.path.getsize(OUT)
    if size > 1048576:
        img.save(OUT, "JPEG", quality=90, optimize=True)
        size = os.path.getsize(OUT)
    if size > 1048576:
        img.save(OUT, "JPEG", quality=82, optimize=True)
        size = os.path.getsize(OUT)
    print("entry.png:", img.size, size, "bytes")


if __name__ == "__main__":
    main()
