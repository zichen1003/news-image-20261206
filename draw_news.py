#!/usr/bin/env python3
"""Draw the 6 December 2026 world-news front page (1024x1024 PNG).

Every headline below was checked against reporting published on
6 December 2026 (Al Jazeera, BBC, Reuters, AP, AFP, CNN, Dawn,
Manila Times). The drawing is original PIL vector-style art: flat
shapes, pictograms and text only -- no photographs, no copied artwork.

Run:  python3 draw_news.py  (writes entry.png here)
"""

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

CREAM = (247, 243, 232)
INK = (20, 38, 63)
NAVY = (20, 38, 63)
TEAL = (14, 92, 96)
RUST = (178, 58, 32)
GOLD = (214, 158, 32)
SLATE = (84, 96, 110)
WHITE = (255, 255, 255)
DARKRED = (140, 30, 22)
ORANGE = (224, 110, 30)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, xy, text, fnt, width, fill, leading=28):
    x, y = xy
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def kicker(draw, x, y, text, colour):
    draw.text((x, y), text, font=font(SANS_B, 19), fill=colour)
    return y + 27


def headline(draw, x, y, text, size, width, fill=INK, leading=None):
    fnt = font(SERIF, size)
    lead = leading or int(size * 1.18)
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += lead
    return y


def panel(draw, box, fill, outline=INK, width=3):
    draw.rounded_rectangle(box, radius=14, fill=fill, outline=outline, width=width)


def flame(draw, cx, cy, s, colour=ORANGE):
    """A simple flame pictogram centred at (cx, cy), height ~s."""
    pts = [
        (cx, cy - s),
        (cx + s * 0.42, cy - s * 0.25),
        (cx + s * 0.30, cy + s * 0.10),
        (cx + s * 0.55, cy + s * 0.45),
        (cx, cy + s * 0.62),
        (cx - s * 0.55, cy + s * 0.45),
        (cx - s * 0.30, cy + s * 0.10),
        (cx - s * 0.42, cy - s * 0.25),
    ]
    draw.polygon(pts, fill=colour)
    draw.ellipse([cx - s * 0.20, cy - s * 0.05, cx + s * 0.20, cy + s * 0.40],
                 fill=(255, 214, 90))


def tanker(draw, x, y, w, h, hull, deck):
    """A side-on oil tanker silhouette."""
    draw.polygon([(x, y + h * 0.45), (x + w, y + h * 0.45),
                  (x + w * 0.94, y + h), (x + w * 0.06, y + h)],
                 fill=hull)
    draw.rectangle([x + w * 0.08, y, x + w * 0.30, y + h * 0.45], fill=deck)
    draw.rectangle([x + w * 0.72, y + h * 0.10, x + w * 0.88, y + h * 0.45],
                   fill=deck)
    draw.rectangle([x + w * 0.76, y - h * 0.22, x + w * 0.84, y + h * 0.10],
                   fill=hull)


def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)

    # ---- Masthead -------------------------------------------------
    d.rectangle([0, 0, W, 148], fill=NAVY)
    d.rectangle([0, 148, W, 156], fill=GOLD)
    d.text((36, 22), "THE WORLD IN ONE DAY", font=font(SERIF, 58), fill=WHITE)
    d.text((36, 98), "SUNDAY  6  DECEMBER  2026",
           font=font(SANS_B, 26), fill=(255, 214, 90))
    d.text((640, 102), "ONE DAY, ONE PAGE",
           font=font(SANS_B, 20), fill=(190, 205, 220))

    # ---- Hero: Hormuz tankers ------------------------------------
    panel(d, [28, 172, 996, 440], (255, 255, 255))
    # sea band with five tankers
    d.rectangle([44, 356, 980, 424], fill=(38, 84, 120))
    for i, tx in enumerate([70, 250, 430, 610, 790]):
        tanker(d, tx, 366, 150, 44, (40, 48, 58), (200, 210, 220))
        flame(d, tx + 55 + (i % 2) * 40, 346, 22)
        flame(d, tx + 110, 350, 17)
    d.rectangle([44, 416, 980, 424], fill=(20, 60, 90))
    y = kicker(d, 52, 188, "STRAIT OF HORMUZ  •  MIDDLE EAST", RUST)
    y = headline(d, 52, y, "Five tankers ablaze in the Strait", 44, 880)
    y = para(d, (52, y + 6),
             "Explosions and fires break out aboard five oil tankers in the "
             "world's busiest oil waterway, Iran says, as the US-Iran war "
             "escalates.",
             font(SANS, 21), 880, INK, 28)

    # ---- Row 2: Fort Hood (left) / Reko Diq (right) --------------
    panel(d, [28, 456, 500, 700], (255, 255, 255))
    y = kicker(d, 48, 472, "FORT HOOD, TEXAS  •  UNITED STATES", DARKRED)
    y = headline(d, 48, y, "Firing squad executes Fort Hood gunman", 30, 428)
    y = para(d, (48, y + 4),
             "Nidal Hasan, who shot dead 13 people in 2009, is executed by "
             "firing squad — the first US military execution since 1961.",
             font(SANS, 19), 428, INK, 26)

    panel(d, [524, 456, 996, 700], (255, 255, 255))
    y = kicker(d, 544, 472, "REKO DIQ, PAKISTAN  •  ASIA", TEAL)
    y = headline(d, 544, y, "Mine siege ends: eight hostages dead", 30, 428)
    y = para(d, (544, y + 4),
             "Gunmen storm a gold-and-copper mine camp and seize foreign "
             "workers. Pakistan says all the attackers are killed — but "
             "eight hostages are dead.",
             font(SANS, 19), 428, INK, 26)

    # ---- Row 3: Riyadh / Fujian tunnel ---------------------------
    panel(d, [28, 704, 500, 884], (255, 255, 255))
    y = kicker(d, 48, 720, "RIYADH  •  YEMEN WAR", RUST)
    y = headline(d, 48, y, "Missile aimed at Riyadh is shot down", 28, 428)
    y = para(d, (48, y + 4),
             "The Saudi-led coalition downs a missile bound for Riyadh "
             "and bombs Sanaa.",
             font(SANS, 19), 428, INK, 24)

    panel(d, [524, 704, 996, 884], (255, 255, 255))
    y = kicker(d, 544, 720, "FUJIAN, CHINA  •  DISASTER", DARKRED)
    y = headline(d, 544, y, "Tunnel fire kills 26 in China", 28, 428)
    y = para(d, (544, y + 4),
             "A truck catches fire in the Jikeng tunnel, trapping a bus "
             "behind it in thick smoke.",
             font(SANS, 19), 428, INK, 24)

    # ---- Also today strip ----------------------------------------
    panel(d, [28, 900, 996, 996], NAVY, outline=NAVY)
    d.text((48, 912), "ALSO TODAY", font=font(SANS_B, 20), fill=(255, 214, 90))
    left_items = [
        "Trump names Mike Waltz as White House press secretary",
        "US probes friendly-fire theory in the downed F-16 case",
    ]
    right_items = [
        "US admiral calls China's satellite weapon test “brazen”",
        "Brazil's Lula has a cancerous skin lesion removed",
    ]
    for col, items in ((48, left_items), (524, right_items)):
        yy = 940
        for item in items:
            for line in wrap(d, "•  " + item, font(SANS, 15), 440):
                d.text((col, yy), line, font=font(SANS, 15), fill=WHITE)
                yy += 19

    img.save("entry.png", optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    main()
