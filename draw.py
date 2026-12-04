#!/usr/bin/env python3
"""Draw THE WORLD TODAY, a one-page newspaper front page summing up
Friday 4 December 2026, and write it to entry.png (1024x1024, < 1 MiB).

Pure Pillow drawing: every picture element (train, capitol, storefront,
chessboard, market chart) is drawn with vector shapes in this file.
No photo, no copied artwork, no network. Deterministic: same bytes
on every run.
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 232)
INK = (18, 18, 18)
RULE = (18, 18, 18)
RED = (178, 34, 34)
BLUE = (28, 68, 128)
SKY = (207, 227, 238)
GREEN = (30, 77, 59)
GOLD = (198, 158, 60)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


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


def para(d, x, y, text, fnt, max_w, leading, color=INK):
    """Draw a wrapped paragraph; returns the y just below it."""
    for line in wrap(d, text, fnt, max_w):
        d.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def headline(d, x, y, text, fnt, max_w, leading):
    return para(d, x, y, text, fnt, max_w, leading)


def box(d, x0, y0, x1, y1, fill=None, outline=INK, width=2):
    d.rectangle([x0, y0, x1, y1], fill=fill, outline=outline, width=width)


def draw_train(d, x0, y0, x1, y1):
    """Kim's armoured train crossing a dawn border: mountains, sun,
    green locomotive with gold trim and red star, two carriages."""
    d.rectangle([x0, y0, x1, y1], fill=SKY)
    # sun
    d.ellipse([x1 - 78, y0 + 14, x1 - 28, y0 + 64], fill=(240, 196, 90))
    # mountains
    d.polygon([(x0, y1 - 70), (x0 + 120, y0 + 55), (x0 + 230, y1 - 70)],
              fill=(122, 154, 176))
    d.polygon([(x0 + 150, y1 - 70), (x0 + 300, y0 + 80), (x0 + 430, y1 - 70)],
              fill=(96, 128, 152))
    # snow caps
    d.polygon([(x0 + 100, y0 + 72), (x0 + 120, y0 + 55), (x0 + 140, y0 + 72)],
              fill=(245, 245, 240))
    # ground
    d.rectangle([x0, y1 - 70, x1, y1], fill=(107, 124, 94))
    # rails
    d.line([(x0, y1 - 26), (x1, y1 - 26)], fill=(60, 50, 40), width=4)
    d.line([(x0, y1 - 12), (x1, y1 - 12)], fill=(60, 50, 40), width=4)
    # smoke
    for cx, cy, r in ((x0 + 96, y0 + 52, 16), (x0 + 116, y0 + 34, 20),
                      (x0 + 142, y0 + 18, 24)):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(232, 232, 228))
    # locomotive + two carriages
    ty0, ty1 = y1 - 108, y1 - 30
    for i, cx0 in enumerate((x0 + 30, x0 + 168, x0 + 306)):
        cx1 = cx0 + 128
        d.rectangle([cx0, ty0, cx1, ty1], fill=GREEN, outline=INK, width=2)
        d.rectangle([cx0, ty0 + 52, cx1, ty0 + 58], fill=GOLD)
        for wx in range(cx0 + 12, cx1 - 12, 30):
            d.rectangle([wx, ty0 + 12, wx + 20, ty0 + 40],
                        fill=(250, 238, 180), outline=INK, width=1)
        if i == 0:  # red star on the locomotive
            sx, sy = cx0 + 64, ty0 + 78
            d.ellipse([sx - 11, sy - 11, sx + 11, sy + 11], fill=RED)
            d.text((sx - 5, sy - 9), "*", font=font(SANS_B, 16),
                   fill=(255, 255, 255))
    # wheels
    for wx in range(x0 + 48, x1 - 20, 34):
        d.ellipse([wx - 9, ty1 - 4, wx + 9, ty1 + 14], fill=INK)
    # little flags on the first carriage
    d.line([(x0 + 60, ty0 - 26), (x0 + 60, ty0)], fill=INK, width=2)
    d.polygon([(x0 + 60, ty0 - 26), (x0 + 86, ty0 - 19), (x0 + 60, ty0 - 12)],
              fill=RED)


def draw_capitol_chip(d, x0, y0, x1, y1):
    """US Capitol dome above a microchip: the Senate hearing story."""
    d.rectangle([x0, y0, x1, y1], fill=(226, 232, 240))
    cx = (x0 + x1) // 2
    # dome
    d.pieslice([cx - 62, y0 + 26, cx + 62, y0 + 130], 180, 360, fill=(240, 240, 235),
               outline=INK, width=2)
    d.rectangle([cx - 62, y0 + 78, cx + 62, y0 + 92], fill=(240, 240, 235),
                outline=INK, width=2)
    d.rectangle([cx - 78, y0 + 92, cx + 78, y0 + 104], fill=(240, 240, 235),
                outline=INK, width=2)
    for i in range(-2, 3):
        d.rectangle([cx + i * 28 - 7, y0 + 106, cx + i * 28 + 7, y0 + 138],
                    fill=(240, 240, 235), outline=INK, width=2)
    d.rectangle([cx - 92, y0 + 138, cx + 92, y0 + 148], fill=(240, 240, 235),
                outline=INK, width=2)
    # flag on the dome
    d.line([(cx, y0 + 8), (cx, y0 + 28)], fill=INK, width=2)
    d.polygon([(cx, y0 + 8), (cx + 22, y0 + 13), (cx, y0 + 18)], fill=RED)
    # chip below the dome
    ch0, ch1 = y1 - 62, y1 - 14
    d.rectangle([cx - 52, ch0, cx + 52, ch1], fill=(24, 24, 28), outline=INK,
                width=2)
    d.rectangle([cx - 30, ch0 + 10, cx + 30, ch1 - 10], fill=(58, 58, 66))
    d.text((cx - 12, ch0 + 16), "AI", font=font(SANS_B, 18),
           fill=(240, 196, 90))
    for px in range(cx - 44, cx + 45, 16):
        d.rectangle([px, ch0 - 8, px + 6, ch0], fill=(120, 120, 120))
        d.rectangle([px, ch1, px + 6, ch1 + 8], fill=(120, 120, 120))
    for py in range(ch0 + 6, ch1 - 6, 16):
        d.rectangle([cx - 60, py, cx - 52, py + 6], fill=(120, 120, 120))
        d.rectangle([cx + 52, py, cx + 60, py + 6], fill=(120, 120, 120))


def draw_storefront(d, x0, y0, x1, y1):
    """A shop front with a striped awning: the Flipkart story."""
    d.rectangle([x0, y0, x1, y1], fill=(238, 232, 214))
    # awning stripes
    ax0, ax1, ay0, ay1 = x0 + 16, x1 - 16, y0 + 58, y0 + 96
    for i in range(8):
        sx0 = ax0 + i * (ax1 - ax0) // 8
        sx1 = ax0 + (i + 1) * (ax1 - ax0) // 8
        d.rectangle([sx0, ay0, sx1, ay1],
                    fill=BLUE if i % 2 == 0 else (250, 250, 245))
    d.rectangle([ax0, ay0, ax1, ay1], outline=INK, width=2)
    # shop sign
    d.rectangle([x0 + 8, y0 + 12, x1 - 8, y0 + 44], fill=INK)
    sign = "FLIPKART"
    sw = d.textlength(sign, font=font(SANS_B, 20))
    d.text((x0 + (x1 - x0 - sw) / 2, y0 + 17), sign, font=font(SANS_B, 20),
           fill=(255, 255, 255))
    # window + door
    d.rectangle([x0 + 24, y0 + 112, x0 + 150, y1 - 16], fill=(180, 214, 230),
                outline=INK, width=2)
    d.line([(x0 + 87, y0 + 112), (x0 + 87, y1 - 16)], fill=INK, width=2)
    d.line([(x0 + 24, y0 + 150), (x0 + 150, y0 + 150)], fill=INK, width=2)
    d.rectangle([x1 - 110, y0 + 112, x1 - 24, y1 - 16], fill=(120, 84, 52),
                outline=INK, width=2)
    d.ellipse([x1 - 100, y0 + 150, x1 - 90, y0 + 160], fill=GOLD)
    # "LAST DAY" tag under the door
    d.rectangle([x1 - 118, y1 - 46, x1 - 16, y1 - 22], fill=(255, 255, 255),
                outline=INK, width=1)
    tag = "LAST DAY"
    tw2 = d.textlength(tag, font=font(SANS_B, 11))
    d.text((x1 - 67 - tw2 / 2, y1 - 43), tag, font=font(SANS_B, 11),
           fill=RED)


def draw_chess(d, x0, y0, x1, y1):
    """A chessboard mid-game: white king cornered, black pieces ahead."""
    d.rectangle([x0, y0, x1, y1], fill=(238, 232, 214))
    s = 18
    ox, oy = x0 + 10, y0 + 8
    pieces = {(0, 0): ("R", 1), (1, 0): ("N", 1), (4, 0): ("K", 1),
              (3, 1): ("P", 1), (5, 2): ("P", 0), (2, 3): ("N", 0),
              (6, 3): ("Q", 0), (4, 5): ("B", 0), (7, 6): ("P", 1),
              (3, 7): ("K", 0)}
    for r in range(8):
        for c in range(8):
            light = (r + c) % 2 == 0
            d.rectangle([ox + c * s, oy + r * s, ox + (c + 1) * s,
                         oy + (r + 1) * s],
                        fill=(240, 217, 181) if light else (181, 136, 99),
                        outline=INK, width=1)
            if (c, r) in pieces:
                letter, white = pieces[(c, r)]
                px, py = ox + c * s, oy + r * s
                d.ellipse([px + 3, py + 3, px + s - 3, py + s - 3],
                          fill=(250, 250, 245) if white else (30, 30, 30),
                          outline=INK, width=1)
                d.text((px + 7, py + 4), letter, font=font(SANS_B, 11),
                       fill=INK if white else (255, 255, 255))
    d.text((ox, oy + 8 * s + 4), "Sindarov 5 — 3 Gukesh",
           font=font(SANS_B, 13), fill=INK)


def draw_chart(d, x0, y0, x1, y1):
    """A rising market line with a 'jobs due' marker."""
    d.rectangle([x0, y0, x1, y1], fill=(232, 240, 232))
    ax0, ay0, ax1, ay1 = x0 + 28, y0 + 22, x1 - 14, y1 - 34
    d.line([(ax0, ay0), (ax0, ay1)], fill=INK, width=2)
    d.line([(ax0, ay1), (ax1, ay1)], fill=INK, width=2)
    pts = [(ax0 + 4, ay1 - 24), (ax0 + 30, ay1 - 40), (ax0 + 56, ay1 - 34),
           (ax0 + 82, ay1 - 60), (ax0 + 108, ay1 - 54), (ax0 + 132, ay1 - 84),
           (ax0 + 152, ay1 - 98)]
    d.line(pts, fill=BLUE, width=4, joint="curve")
    for px, py in pts:
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=BLUE)
    d.text((ax0 + 4, ay0 + 2), "NIKKEI 61,663", font=font(SANS_B, 14),
           fill=BLUE)
    d.text((ax0 + 4, ay0 + 18), "+0.1% at the open", font=font(SANS_B, 13),
           fill=BLUE)
    d.text((ax0 + 96, ay1 - 56), "JOBS DUE", font=font(SANS_B, 13),
           fill=RED)
    d.line([(ax0 + 128, ay1 - 70), (ax0 + 128, ay1 - 40)], fill=RED, width=2)
    d.polygon([(ax0 + 121, ay1 - 40), (ax0 + 135, ay1 - 40), (ax0 + 128, ay1 - 31)],
              fill=RED)


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    m = 28  # margin
    # outer frame
    d.rectangle([10, 10, W - 11, H - 11], outline=INK, width=3)

    # ---- masthead ----
    f_mast = font(SERIF_B, 80)
    title = "THE WORLD TODAY"
    tw = d.textlength(title, font=f_mast)
    d.text(((W - tw) / 2, 24), title, font=f_mast, fill=INK)
    f_meta = font(SANS_B, 21)
    d.text((m, 118), "FRIDAY  4  DECEMBER  2026", font=f_meta, fill=INK)
    right = "ONE DAY  •  ONE PAGE  •  THE WORLD"
    d.text((W - m - d.textlength(right, font=f_meta), 118), right,
           font=f_meta, fill=INK)
    d.line([(m, 148), (W - m, 148)], fill=RULE, width=4)
    d.line([(m, 156), (W - m, 156)], fill=RULE, width=1)

    # ---- lead story: Kim heads home ----
    y = 170
    f_kicker = font(SANS_B, 17)
    d.text((m, y), "THE LEAD  —  ASIA", font=f_kicker, fill=RED)
    y += 30
    # picture left, text right
    pic_x0, pic_y0, pic_x1, pic_y1 = m, y, m + 452, y + 205
    draw_train(d, pic_x0, pic_y0, pic_x1, pic_y1)
    tx = pic_x1 + 20
    tw_ = W - m - tx
    f_h1 = font(SERIF_B, 34)
    y = headline(d, tx, y - 6, "KIM HEADS HOME FROM CHINA",
                 f_h1, tw_, 40)
    f_sub = font(SERIF, 22)
    y = para(d, tx, y + 4,
             "“A new higher stage” for ties with China, Pyongyang says.",
             f_sub, tw_, 26, color=(60, 60, 60))
    f_body = font(SERIF, 18)
    y = para(d, tx, y + 8,
             "North Korea’s Kim Jong Un crossed back into his country at "
             "dawn on Friday aboard his private train, leaving Tianjin "
             "after talks with Xi Jinping. KCNA said the first state "
             "visit advanced ties to a “new higher stage”.",
             f_body, tw_, 23)
    lead_bottom = max(pic_y1, y) + 10
    d.line([(m, lead_bottom), (W - m, lead_bottom)], fill=RULE, width=2)

    # ---- row 2: Huang | Flipkart ----
    y = lead_bottom + 10
    col_w = (W - 2 * m - 20) // 2
    x2 = m + col_w + 20
    # left: Huang
    d.text((m, y), "WASHINGTON", font=f_kicker, fill=RED)
    d.text((x2, y), "BUSINESS  —  INDIA", font=f_kicker, fill=RED)
    y += 26
    pic_h2 = 170
    draw_capitol_chip(d, m, y, m + 150, y + pic_h2)
    draw_storefront(d, x2, y, x2 + 150, y + pic_h2)
    f_h2 = font(SERIF_B, 26)
    f_small = font(SERIF, 17)
    hx, hx2 = m + 164, x2 + 164
    hw = col_w - 164
    yy = headline(d, hx, y - 2, "SENATORS GRILL NVIDIA’S HUANG",
                  f_h2, hw, 30)
    yy = para(d, hx, yy + 4,
              "Senators grilled Nvidia chief Jensen Huang on China chip "
              "ties, a $25m ballroom gift and an affair with a woman US "
              "intelligence suspects is a spy. They will subpoena "
              "Commerce chief Lutnick if he skips a Dec 17 hearing.",
              f_small, hw, 22)
    yy2 = headline(d, hx2, y - 2, "FLIPKART CHIEF STEPS DOWN TODAY",
                   f_h2, hw, 30)
    yy2 = para(d, hx2, yy2 + 4,
               "Kalyan Krishnamurthy leaves after 11 years at the helm. "
               "Ex-BlackRock Asia-Pacific chair Rohit Bhagat takes over "
               "as CEO in late February; Balaji Thiagarajan leads in the "
               "interim.",
               f_small, hw, 22)
    row2_bottom = max(y + pic_h2, yy, yy2) + 6
    d.line([(m, row2_bottom), (W - m, row2_bottom)], fill=RULE, width=2)

    # ---- row 3: Chess | Markets ----
    y = row2_bottom + 10
    d.text((m, y), "SPORT  —  GENEVA", font=f_kicker, fill=RED)
    d.text((x2, y), "MARKETS", font=f_kicker, fill=RED)
    y += 26
    draw_chess(d, m, y, m + 180, y + pic_h2)
    draw_chart(d, x2, y, x2 + 200, y + pic_h2)
    yy = headline(d, m + 196, y - 2, "SINDAROV STILL TWO CLEAR",
                  f_h2, col_w - 196, 30)
    yy = para(d, m + 196, yy + 4,
              "Gukesh and Sindarov drew game eight in 41 moves. Sindarov "
              "leads 5–3 with six left; Gukesh must win to save his title.",
              f_small, col_w - 196, 22)
    yy2 = headline(d, x2 + 216, y - 2, "NIKKEI EDGES UP; JOBS DUE",
                   f_h2, col_w - 216, 30)
    yy2 = para(d, x2 + 216, yy2 + 4,
               "Tokyo’s Nikkei opened 0.1% higher, led by chip stocks. "
               "Investors now await the US November jobs report, due "
               "later today.",
               f_small, col_w - 216, 22)
    row3_bottom = max(y + pic_h2, yy, yy2) + 6
    d.line([(m, row3_bottom), (W - m, row3_bottom)], fill=RULE, width=2)

    # ---- ticker ----
    ty0 = row3_bottom + 6
    ty1 = ty0 + 32
    d.rectangle([m, ty0, W - m, ty1], fill=INK)
    f_tick = font(SANS_B, 19)
    tick = ("TODAY  •  Trump at TSMC’s Arizona groundbreaking, "
            "then the Reagan defense forum")
    d.text((m + 12, ty0 + 7), tick, font=f_tick, fill=(255, 255, 255))

    # ---- footer: sources ----
    f_foot = font(SANS, 12)
    foot = ("Sources: Reuters  •  KCNA via Korea JoongAng Daily  •  The Hindu "
            "BusinessLine  •  Walmart  •  Chess.com  •  ChessBase  •  Dow Jones / WSJ")
    d.text((m, ty1 + 3), foot, font=f_foot, fill=(90, 90, 90))
    foot2 = ("All stories happened, or were first reported, on 4 December 2026  •  "
             "THE WORLD TODAY  •  make.fun news-image-20261204")
    d.text((m, ty1 + 15), foot2, font=f_foot, fill=(90, 90, 90))

    return img


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    img = render()
    path = os.path.join(out_dir, "entry.png")
    img.save(path, format="PNG", optimize=True)
    print("wrote", path, img.size)


if __name__ == "__main__":
    main()
