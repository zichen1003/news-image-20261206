"""Draw a one-page newspaper image summing up 6 December 2026.

Everything here is original vector art drawn with Pillow: no photos,
no downloaded assets, no network. The picture is a 1024x1024 front
page in Chinese with an English date line, built from simple shapes
(rectangles, polygons, ellipses) and text laid out by hand.

Run directly:  MAKEFUN_OUTPUT_DIR=out python3 draw_news.py
Or through main.py, which imports this module.
"""

import math
import os
import re

from PIL import Image, ImageDraw, ImageFont

WIDTH = 1024
HEIGHT = 1024

PAPER = (247, 242, 231)
PANEL = (255, 253, 247)
INK = (26, 26, 26)
NAVY = (29, 53, 87)
RED = (178, 39, 30)
GRAY = (107, 107, 107)
GOLD = (201, 162, 39)
SEA = (23, 54, 79)
SKY = (215, 227, 234)
TEAL = (0, 110, 110)
GREEN = (34, 90, 60)

SERIF_BOLD_PATHS = [
    "/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc",
    "/usr/share/fonts/truetype/noto/NotoSerifCJK-Bold.ttc",
    "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
]
SANS_PATHS = [
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
    "/usr/share/fonts/truetype/noto/NotoSansCJK-Regular.ttc",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
]
SANS_BOLD_PATHS = [
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc",
    "/usr/share/fonts/truetype/noto/NotoSansCJK-Bold.ttc",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
]
LATIN_SERIF_PATHS = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
]


def _load(paths, size):
    for path in paths:
        try:
            return ImageFont.truetype(path, size)
        except Exception:
            continue
    try:
        return ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size
        )
    except Exception:
        return ImageFont.load_default()


def _font(kind, size):
    if kind == "serif_bold":
        return _load(SERIF_BOLD_PATHS, size)
    if kind == "sans_bold":
        return _load(SANS_BOLD_PATHS, size)
    if kind == "latin_serif":
        return _load(LATIN_SERIF_PATHS, size)
    return _load(SANS_PATHS, size)


_TOKEN_RE = re.compile(
    r"[A-Za-z0-9]+(?:[.'\-/][A-Za-z0-9]+)*"
    r"|[\u3000-\u303f\u3400-\u4dbf\u4e00-\u9fff\uff00-\uffef]"
    r"|\s+|.",
    re.UNICODE,
)


def wrap_text(text, font, max_width):
    """Greedy wrap: CJK characters break anywhere, Latin words stay whole."""
    lines = []
    current = ""
    for token in _TOKEN_RE.findall(text):
        if token.isspace():
            if current and font.getlength(current + token) <= max_width:
                current += token
            continue
        trial = current + token
        if font.getlength(trial) <= max_width:
            current = trial
            continue
        if current:
            lines.append(current)
        current = token
        while font.getlength(current) > max_width and len(current) > 1:
            cut = 1
            while (
                cut < len(current)
                and font.getlength(current[: cut + 1]) <= max_width
            ):
                cut += 1
            lines.append(current[:cut])
            current = current[cut:]
    if current:
        lines.append(current)
    return lines


def draw_block(draw, x, y, text, font, fill, max_width, line_height,
               max_lines=None):
    """Draw wrapped text; return the y just below the last line."""
    lines = wrap_text(text, font, max_width)
    if max_lines is not None and len(lines) > max_lines:
        lines = lines[:max_lines]
        lines[-1] = lines[-1][:-1] + "…"
    for line in lines:
        draw.text((x, y), line, font=font, fill=fill)
        y += line_height
    return y


def star_points(cx, cy, r_out, r_in, points=5, rotate=-90):
    pts = []
    for i in range(points * 2):
        radius = r_out if i % 2 == 0 else r_in
        angle = math.radians(rotate + i * 180.0 / points)
        pts.append((cx + radius * math.cos(angle),
                    cy + radius * math.sin(angle)))
    return pts


def draw_flame(draw, cx, base_y, height, width):
    """A small stylised flame: orange outer, yellow inner."""
    half = width / 2.0
    outer = [
        (cx - half, base_y),
        (cx - half * 0.7, base_y - height * 0.45),
        (cx - half * 0.2, base_y - height * 0.7),
        (cx, base_y - height),
        (cx + half * 0.35, base_y - height * 0.62),
        (cx + half * 0.8, base_y - height * 0.4),
        (cx + half, base_y),
    ]
    draw.polygon(outer, fill=(230, 120, 20))
    inner = [
        (cx - half * 0.45, base_y),
        (cx - half * 0.2, base_y - height * 0.4),
        (cx, base_y - height * 0.62),
        (cx + half * 0.25, base_y - height * 0.35),
        (cx + half * 0.45, base_y),
    ]
    draw.polygon(inner, fill=(245, 200, 40))


def draw_lead_art(draw, x0, y0, x1, y1):
    """Five tankers on a strait, two burning, smoke rising."""
    draw.rectangle([x0, y0, x1, y0 + 46], fill=SKY)
    draw.ellipse([x1 - 52, y0 + 10, x1 - 28, y0 + 34], fill=(245, 205, 90))
    draw.rectangle([x0, y0 + 40, x1, y0 + 52], fill=(120, 145, 165))
    draw.rectangle([x0, y0 + 52, x1, y1], fill=SEA)
    for i in range(5):
        tx = x0 + 8 + i * 66
        ty = y0 + 62 + (i % 2) * 14
        hull_w = 58
        draw.rectangle([tx, ty, tx + hull_w, ty + 16], fill=(18, 18, 20))
        draw.rectangle([tx, ty + 13, tx + hull_w, ty + 16], fill=RED)
        draw.rectangle([tx + 34, ty - 12, tx + 52, ty], fill=(232, 232, 226))
        draw.rectangle([tx + 8, ty - 10, tx + 16, ty], fill=(200, 60, 40))
        draw.line([tx + 52, ty - 12, tx + 58, ty - 4], fill=(232, 232, 226),
                  width=2)
        if i in (1, 3):
            draw_flame(draw, tx + 30, ty - 10, 26, 22)
            draw.ellipse([tx + 18, ty - 40, tx + 34, ty - 28],
                         fill=(150, 150, 150))
            draw.ellipse([tx + 26, ty - 50, tx + 44, ty - 36],
                         fill=(170, 170, 170))
    for wx in (x0 + 30, x0 + 150, x0 + 260):
        draw.line([wx, y1 - 12, wx + 34, y1 - 12], fill=(140, 175, 200),
                  width=2)


def draw_icon_star(draw, ix, iy, size):
    cx, cy = ix + size / 2, iy + size / 2
    draw.polygon(star_points(cx, cy, size * 0.46, size * 0.19), fill=NAVY)
    draw.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=GOLD)


def draw_icon_mountains(draw, ix, iy, size):
    draw.ellipse([ix + size - 18, iy + 4, ix + size - 6, iy + 16],
                 fill=GOLD)
    draw.polygon([(ix, iy + size), (ix + size * 0.45, iy + size * 0.25),
                  (ix + size * 0.8, iy + size)], fill=(96, 84, 70))
    draw.polygon([(ix + size * 0.35, iy + size),
                  (ix + size * 0.72, iy + size * 0.15),
                  (ix + size, iy + size)], fill=(60, 54, 46))
    draw.polygon([(ix + size * 0.63, iy + size * 0.32),
                  (ix + size * 0.72, iy + size * 0.15),
                  (ix + size * 0.81, iy + size * 0.32)],
                 fill=(245, 245, 240))


def draw_icon_missile(draw, ix, iy, size):
    draw.line([ix + 6, iy + size - 8, ix + size - 16, iy + 14],
              fill=INK, width=4)
    draw.polygon([(ix + size - 16, iy + 14), (ix + size - 2, iy + 10),
                  (ix + size - 10, iy + 26)], fill=RED)
    draw.polygon(star_points(ix + size - 10, iy + 10, 11, 4.5),
                 fill=GOLD)
    for k in range(3):
        yy = iy + 18 + k * 10
        draw.line([ix + 2, yy, ix + 12, yy], fill=GRAY, width=2)


def draw_icon_tunnel(draw, ix, iy, size):
    draw.rectangle([ix + 4, iy + size * 0.45, ix + size - 4, iy + size],
                   fill=(70, 70, 70))
    draw.pieslice([ix + 4, iy + 2, ix + size - 4, iy + size * 0.9],
                  180, 360, fill=(70, 70, 70))
    draw.rectangle([ix + 14, iy + size * 0.55, ix + size - 14, iy + size],
                   fill=(20, 20, 20))
    draw.pieslice([ix + 14, iy + 14, ix + size - 14, iy + size],
                  180, 360, fill=(20, 20, 20))
    draw_flame(draw, ix + size / 2, iy + size - 6, 26, 20)
    draw.line([ix, iy + size - 2, ix + size, iy + size - 2],
              fill=GOLD, width=3)


ICON_DRAWERS = {
    "star": draw_icon_star,
    "mountains": draw_icon_mountains,
    "missile": draw_icon_missile,
    "tunnel": draw_icon_tunnel,
}


def draw_story_cell(draw, x, y, w, h, accent, kicker, headline, body,
                    icon):
    draw.rectangle([x, y, x + w, y + h], fill=PANEL, outline=INK, width=2)
    draw.rectangle([x, y, x + 6, y + h], fill=accent)
    draw.text((x + 18, y + 12), kicker, font=_font("sans_bold", 15),
              fill=accent)
    ICON_DRAWERS[icon](draw, x + w - 16 - 56, y + 10, 56)
    bottom = draw_block(draw, x + 18, y + 36, headline,
                        _font("serif_bold", 26), INK, w - 32 - 72, 32,
                        max_lines=2)
    draw_block(draw, x + 18, bottom + 8, body, _font("sans", 18), INK,
               w - 36, 23, max_lines=2)


def render():
    img = Image.new("RGB", (WIDTH, HEIGHT), PAPER)
    draw = ImageDraw.Draw(img)
    draw.rectangle([20, 20, 1004, 1004], outline=INK, width=3)
    draw.rectangle([28, 28, 996, 996], outline=INK, width=1)

    # Masthead: the day, named in English and in Chinese.
    date_font = _font("latin_serif", 25)
    date_text = "SUNDAY · 6 DECEMBER 2026"
    draw.text((WIDTH / 2, 44), date_text, font=date_font, fill=NAVY,
              anchor="ma")
    draw.text((WIDTH / 2, 72), "环球新闻", font=_font("serif_bold", 76),
              fill=INK, anchor="ma")
    draw.text((WIDTH / 2, 156),
              "ONE DAY'S WORLD NEWS IN A SINGLE PAGE · 2026年12月6日 星期日",
              font=_font("sans", 16), fill=GRAY, anchor="ma")
    draw.line([36, 184, 988, 184], fill=INK, width=2)

    # Lead story: five tankers on fire in the Strait of Hormuz.
    draw.rectangle([36, 196, 988, 492], fill=PANEL, outline=INK, width=2)
    draw.text((52, 210), "头 条 ｜ TOP STORY", font=_font("sans_bold", 17),
              fill=RED)
    draw.text((52, 236), "霍尔木兹海峡五艘油轮爆炸起火",
              font=_font("serif_bold", 38), fill=INK)
    draw.text((52, 284),
              "伊朗称油轮在海峡遇袭起火，全球最繁忙的石油通道骤然紧张",
              font=_font("sans", 21), fill=NAVY)
    draw.line([52, 316, 972, 316], fill=(200, 195, 180), width=1)
    draw_block(draw, 52, 330,
               "伊朗方面表示，五艘油轮在霍尔木兹海峡发生爆炸并起火。这条"
               "全球最繁忙的石油通道之一局势骤然升级，各方密切关注事态发展。",
               _font("sans", 20), INK, 548, 29, max_lines=4)
    draw.text((52, 428), "—— 据伊朗方面通报", font=_font("sans", 16),
              fill=GRAY)
    draw_lead_art(draw, 624, 326, 972, 452)
    draw.text((624, 460), "原创示意图：海峡上的油轮与火光",
              font=_font("sans", 13), fill=GRAY)

    # Four more stories in a two-by-two grid.
    cells = [
        (36, 508, NAVY, "美国 ｜ UNITED STATES",
         "Fort Hood枪手被行刑队处决",
         "尼达尔·哈桑2009年在胡德堡枪杀13人，今日被行刑队处决——"
         "美军自1961年以来首次执行死刑。", "star"),
        (520, 508, RED, "巴基斯坦 ｜ PAKISTAN",
         "金铜矿营地遇袭 8名人质死亡",
         "武装分子袭击Reko Diq矿场，劫持外籍工人；袭击者被击毙，"
         "8名人质遇难，含澳大利亚、南非公民。", "mountains"),
        (36, 692, TEAL, "也门 · 沙特 ｜ MIDDLE EAST",
         "导弹射向利雅得被拦截",
         "胡塞武装向沙特首都利雅得发射导弹，被防空系统拦截；沙特联军"
         "随后空袭胡塞控制的萨那。", "missile"),
        (520, 692, GREEN, "中国 ｜ CHINA",
         "福建吉坑隧道火灾 26人遇难",
         "福建吉坑（Jikeng）隧道发生火灾，造成26人死亡。",
         "tunnel"),
    ]
    for cx, cy, accent, kicker, headline, body, icon in cells:
        draw_story_cell(draw, cx, cy, 468, 168, accent, kicker, headline,
                        body, icon)

    # Also today: four shorter items from the same day.
    draw.rectangle([36, 876, 988, 968], fill=PANEL, outline=INK, width=2)
    draw.rectangle([36, 876, 988, 910], fill=NAVY)
    draw.text((52, 883), "ALSO TODAY ｜ 今日其他",
              font=_font("sans_bold", 19), fill=(255, 255, 255))
    today = [
        ("特朗普任命迈克·沃尔兹为白宫新闻秘书", 52, 922),
        ("美方调查F-16被友军误击的可能", 524, 922),
        ("美海军上将：中方卫星武器试验“明目张胆”", 52, 946),
        ("巴西总统卢拉切除癌性皮肤病变", 524, 946),
    ]
    item_font = _font("sans", 18)
    for text, tx, ty in today:
        draw.text((tx, ty), "•", font=item_font, fill=RED)
        draw.text((tx + 22, ty), text, font=item_font, fill=INK)

    draw.text((WIDTH / 2, 978),
              "本页内容综合2026年12月6日当日公开报道 · 插图为原创绘制",
              font=_font("sans", 13), fill=GRAY, anchor="ma")
    return img


def save_image(path):
    img = render()
    assert img.size == (WIDTH, HEIGHT)
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    img.save(path, format="PNG")
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    save_image(path)
    print("wrote %s (%d bytes)" % (path, os.path.getsize(path)))


if __name__ == "__main__":
    main()
