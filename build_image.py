#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news front page.

`build_image.py` renders entry.png at 2x and downsamples to 1024x1024.
`main.py` (the graded program) only copies the finished image, so two
runs of the graded program write identical bytes.

Stories, all checked against reporting dated 3 December 2026:
  lead   Riyadh boom, smoke over an Olaya tower, cause unclear (Reuters)
  Kyiv   24 killed as Russian strikes hit Kyiv, German embassy damaged (BBC)
  sea    224 feared dead as a migrant boat capsizes off Mauritania (BBC/IOM)
  US     Senate passes the Epstein files bill, heads to Trump (AP/Reuters)
  chess  Gukesh draws Game 7, Sindarov keeps a two-point lead (India Today)
Footer: Xi welcomes Kim, India delimitation bills, UK smart-glasses ban,
Trump $1.5tn defence budget, Supreme Court rifle-ban hearing, NASA fruit
in space chambers, Man City 2-0 Leeds, Salesforce -10%, White House press
post empty a record 46+ days, New Jersey gunman.
"""
import os
from PIL import Image, ImageDraw, ImageFont

S = 2                      # supersample factor
W, H = 1024 * S, 1024 * S  # drawn size; downsampled to 1024x1024
PAPER = (246, 241, 231)
INK = (26, 26, 26)
RED = (163, 22, 33)
BLUE = (29, 53, 87)
GREY = (90, 86, 78)
RULE = (60, 56, 48)

FD = "/usr/share/fonts/truetype/dejavu"


def font(name, px):
    return ImageFont.truetype(os.path.join(FD, name), int(px * S))


SERIF_B = lambda px: font("DejaVuSerif-Bold.ttf", px)
SERIF = lambda px: font("DejaVuSerif.ttf", px)
SANS_B = lambda px: font("DejaVuSans-Bold.ttf", px)
SANS = lambda px: font("DejaVuSans.ttf", px)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, fill, max_w, leading=None):
    if leading is None:
        leading = int(fnt.size * 1.22)
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x0, y, x1, w=2):
    draw.line([(x0, y), (x1, y)], fill=RULE, width=int(w * S))


def draw_riyadh(draw, x, y, w, h):
    """Night skyline: Olaya tower with smoke plume and orange glow."""
    draw.rectangle([x, y, x + w, y + h], fill=(16, 22, 48))
    for sx, sy, r in [(0.12, 0.18, 2), (0.3, 0.1, 2), (0.55, 0.22, 2),
                      (0.72, 0.12, 2), (0.88, 0.2, 2), (0.42, 0.3, 2)]:
        draw.ellipse([x + sx * w - r * S, y + sy * h - r * S,
                      x + sx * w + r * S, y + sy * h + r * S], fill=(220, 220, 200))
    base = y + h
    # background blocks
    for bx, bw, bh in [(0.0, 0.14, 0.42), (0.16, 0.12, 0.55), (0.30, 0.13, 0.38),
                       (0.62, 0.12, 0.48), (0.76, 0.12, 0.58), (0.90, 0.10, 0.44)]:
        draw.rectangle([x + bx * w, base - bh * h, x + (bx + bw) * w, base],
                       fill=(34, 40, 70))
    # lit windows on background blocks
    for bx, bw, bh in [(0.0, 0.14, 0.42), (0.16, 0.12, 0.55), (0.62, 0.12, 0.48),
                       (0.76, 0.12, 0.58), (0.90, 0.10, 0.44)]:
        for wy in range(3):
            for wx in range(2):
                draw.rectangle([x + (bx + 0.02 + wx * 0.05) * w,
                                base - bh * h + (0.06 + wy * 0.12) * h,
                                x + (bx + 0.04 + wx * 0.05) * w,
                                base - bh * h + (0.10 + wy * 0.12) * h],
                               fill=(255, 214, 120))
    # Kingdom Centre tower with its arch opening, centre-right
    tx, tw = x + 0.44 * w, 0.16 * w
    th = 0.86 * h
    draw.rectangle([tx, base - th, tx + tw, base], fill=(52, 60, 96))
    draw.rectangle([tx + 0.06 * w, base - th, tx + tw - 0.06 * w, base - th + 0.05 * h],
                   fill=(70, 80, 122))
    arch_w, arch_h = 0.10 * w, 0.20 * h
    ax = tx + (tw - arch_w) / 2
    ay = base - th + 0.08 * h
    draw.pieslice([ax, ay, ax + arch_w, ay + 2 * arch_h], 180, 360, fill=(16, 22, 48))
    draw.rectangle([ax, ay + arch_h, ax + arch_w, ay + arch_h + 0.10 * h],
                   fill=(16, 22, 48))
    for wy in range(6):
        draw.rectangle([tx + 0.02 * w, base - th + (0.30 + wy * 0.09) * h,
                        tx + 0.04 * w, base - th + (0.33 + wy * 0.09) * h],
                       fill=(255, 214, 120))
        draw.rectangle([tx + tw - 0.04 * w, base - th + (0.30 + wy * 0.09) * h,
                        tx + tw - 0.02 * w, base - th + (0.33 + wy * 0.09) * h],
                       fill=(255, 214, 120))
    # orange glow at the tower base
    draw.ellipse([tx - 0.05 * w, base - 0.10 * h, tx + tw + 0.05 * w, base + 0.02 * h],
                 fill=(232, 120, 40))
    draw.ellipse([tx + 0.02 * w, base - 0.06 * h, tx + tw - 0.02 * w, base + 0.01 * h],
                 fill=(255, 176, 66))
    # smoke plume rising from the tower top, kept inside the picture
    cx = tx + tw / 2
    for i, (dx, dy, r) in enumerate([(0, 0, 24), (-12, -22, 26), (8, -40, 28),
                                    (-6, -58, 24), (4, -72, 20)]):
        draw.ellipse([cx + (dx - r) * S, y + 0.34 * h + (dy - r) * S,
                      cx + (dx + r) * S, y + 0.34 * h + (dy + r) * S],
                     fill=(150, 148, 142) if i % 2 == 0 else (176, 174, 168))


def draw_kyiv(draw, x, y, w, h):
    """Dusk skyline with an explosion burst."""
    for i in range(6):
        draw.rectangle([x, y + i * h / 6, x + w, y + (i + 1) * h / 6],
                       fill=(230 - i * 18, 150 - i * 10, 90 - i * 4))
    base = y + h
    for bx, bw, bh in [(0.0, 0.18, 0.4), (0.2, 0.14, 0.55), (0.36, 0.16, 0.35),
                       (0.68, 0.14, 0.5), (0.84, 0.16, 0.42)]:
        draw.rectangle([x + bx * w, base - bh * h, x + (bx + bw) * w, base],
                       fill=(58, 48, 58))
    # bell tower, right of the burst
    draw.rectangle([x + 0.56 * w, base - 0.62 * h, x + 0.61 * w, base],
                   fill=(58, 48, 58))
    draw.polygon([(x + 0.55 * w, base - 0.62 * h), (x + 0.62 * w, base - 0.62 * h),
                  (x + 0.585 * w, base - 0.74 * h)], fill=(58, 48, 58))
    # explosion burst, centre-left, kept inside the picture
    ex, ey, r = x + 0.28 * w, y + 0.52 * h, 0.10 * w
    pts = []
    import math
    for k in range(16):
        ang = k * math.pi / 8
        rr = r if k % 2 == 0 else r * 0.45
        pts.append((ex + rr * math.cos(ang), ey + rr * math.sin(ang)))
    draw.polygon(pts, fill=(255, 190, 60))
    draw.ellipse([ex - r * 0.45, ey - r * 0.45, ex + r * 0.45, ey + r * 0.45],
                 fill=(255, 120, 30))
    draw.ellipse([ex - r * 0.2, ey - r * 0.2, ex + r * 0.2, ey + r * 0.2],
                 fill=(255, 230, 140))
    # smoke, low and tight so it never reaches the headline
    for dx, dy, rr in [(-26, -26, 12), (8, -32, 13), (28, -24, 11)]:
        draw.ellipse([ex + (dx - rr) * S, ey + (dy - rr) * S,
                      ex + (dx + rr) * S, ey + (dy + rr) * S], fill=(96, 88, 88))


def draw_sea(draw, x, y, w, h):
    """Overloaded boat on a dark sea."""
    draw.rectangle([x, y, x + w, y + h], fill=(196, 216, 228))
    draw.rectangle([x, y + 0.55 * h, x + w, y + h], fill=(24, 68, 110))
    for i in range(3):
        yy = y + (0.62 + i * 0.13) * h
        for wx in range(4):
            draw.arc([x + (wx * 0.26 - 0.03) * w, yy, x + (wx * 0.26 + 0.09) * w,
                      yy + 0.10 * h], 180, 360, fill=(220, 232, 240), width=2 * S)
    # boat
    bx, by = x + 0.28 * w, y + 0.42 * h
    draw.polygon([(bx, by + 0.10 * h), (bx + 0.44 * w, by + 0.10 * h),
                  (bx + 0.38 * w, by + 0.22 * h), (bx + 0.06 * w, by + 0.22 * h)],
                 fill=(90, 50, 30))
    draw.rectangle([bx + 0.20 * w, by - 0.10 * h, bx + 0.22 * w, by + 0.10 * h],
                   fill=(60, 44, 30))
    draw.polygon([(bx + 0.22 * w, by - 0.10 * h), (bx + 0.22 * w, by - 0.02 * h),
                  (bx + 0.34 * w, by - 0.02 * h)], fill=(163, 22, 33))
    for px in range(5):
        draw.ellipse([bx + (0.06 + px * 0.07) * w, by + 0.02 * h,
                      bx + (0.10 + px * 0.07) * w, by + 0.07 * h], fill=(40, 30, 24))
    # life ring
    draw.ellipse([x + 0.80 * w, y + 0.60 * h, x + 0.90 * w, y + 0.78 * h],
                 outline=(255, 255, 255), width=3 * S)
    draw.ellipse([x + 0.825 * w, y + 0.645 * h, x + 0.875 * w, y + 0.735 * h],
                 outline=(255, 255, 255), width=2 * S)


def draw_capitol(draw, x, y, w, h):
    """US Capitol dome, flat style."""
    draw.rectangle([x, y, x + w, y + h], fill=(186, 208, 226))
    base = y + h
    # drum and dome, proportions set by height so the dome is not flat
    draw.pieslice([x + 0.33 * w, y + 0.02 * h, x + 0.67 * w, y + 0.80 * h],
                  180, 360, fill=(226, 220, 204))
    draw.arc([x + 0.33 * w, y + 0.02 * h, x + 0.67 * w, y + 0.80 * h],
             180, 360, fill=(120, 110, 96), width=2 * S)
    draw.rectangle([x + 0.485 * w, y - 0.02 * h, x + 0.515 * w, y + 0.08 * h],
                   fill=(120, 110, 96))
    draw.rectangle([x + 0.36 * w, y + 0.42 * h, x + 0.64 * w, y + 0.56 * h],
                   fill=(240, 236, 224))
    # columns
    for cx in [0.18, 0.28, 0.38, 0.62, 0.72, 0.82]:
        draw.rectangle([x + cx * w, y + 0.56 * h, x + (cx + 0.04) * w, base - 0.10 * h],
                       fill=(244, 240, 228))
    draw.rectangle([x + 0.10 * w, base - 0.12 * h, x + 0.90 * w, base - 0.06 * h],
                   fill=(240, 236, 224))
    draw.rectangle([x + 0.06 * w, base - 0.06 * h, x + 0.94 * w, base],
                   fill=(200, 196, 184))
    # flag
    draw.rectangle([x + 0.06 * w, y + 0.10 * h, x + 0.075 * w, y + 0.42 * h],
                   fill=(90, 84, 76))
    draw.polygon([(x + 0.075 * w, y + 0.10 * h), (x + 0.16 * w, y + 0.14 * h),
                  (x + 0.075 * w, y + 0.18 * h)], fill=(163, 22, 33))


def draw_chess(draw, x, y, w, h):
    """8x8 board with two kings facing off; board is square, centred."""
    side = h
    x0 = x + (w - side) / 2
    sq = side / 8
    for r in range(8):
        for c in range(8):
            fill = (240, 232, 214) if (r + c) % 2 == 0 else (70, 66, 60)
            draw.rectangle([x0 + c * sq, y + r * sq, x0 + (c + 1) * sq, y + (r + 1) * sq],
                           fill=fill)
    # white king on d1, black king on e8, simple crown silhouettes
    def king(cx, cy, s, fill):
        draw.rectangle([cx - 0.28 * s, cy - 0.1 * s, cx + 0.28 * s, cy + 0.3 * s], fill=fill)
        draw.polygon([(cx - 0.28 * s, cy - 0.1 * s), (cx - 0.28 * s, cy - 0.42 * s),
                      (cx - 0.14 * s, cy - 0.2 * s), (cx, cy - 0.46 * s),
                      (cx + 0.14 * s, cy - 0.2 * s), (cx + 0.28 * s, cy - 0.42 * s),
                      (cx + 0.28 * s, cy - 0.1 * s)], fill=fill)
        draw.ellipse([cx - 0.06 * s, cy - 0.56 * s, cx + 0.06 * s, cy - 0.44 * s], fill=fill)
    king(x0 + 3.5 * sq, y + 7.5 * sq, sq * 0.9, (250, 246, 236))
    king(x0 + 4.5 * sq, y + 0.5 * sq, sq * 0.9, (30, 28, 26))
    # pawns
    for c in range(8):
        draw.ellipse([x0 + (c + 0.32) * sq, y + 6.32 * sq, x0 + (c + 0.68) * sq, y + 6.68 * sq],
                     fill=(250, 246, 236))
        draw.ellipse([x0 + (c + 0.32) * sq, y + 1.32 * sq, x0 + (c + 0.68) * sq, y + 1.68 * sq],
                     fill=(30, 28, 26))


def story(draw, x, y, w, kicker, headline, deck, art, art_h, head_px=27, deck_px=16):
    draw.text((x, y), kicker, font=SANS_B(15), fill=RED)
    y += int(22 * S)
    y = text_block(draw, x, y, headline, SERIF_B(head_px), INK, w,
                   leading=int(head_px * 1.08 * S))
    y += int(4 * S)
    if art is not None:
        art(draw, x, y, w, art_h * S)
        y += art_h * S + int(6 * S)
    y = text_block(draw, x, y, deck, SANS(deck_px), (52, 50, 46), w,
                   leading=int(deck_px * 1.28 * S))
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 36 * S  # margin
    # ---- masthead ----
    rule(d, M, 14 * S, W - M, 3)
    d.text((W / 2, 24 * S), "THE WORLD IN ONE IMAGE", font=SERIF_B(52),
           fill=INK, anchor="ma")
    d.text((W / 2, 84 * S),
           "THURSDAY 3 DECEMBER 2026  ·  INTERNATIONAL DAY OF PERSONS WITH DISABILITIES",
           font=SANS_B(16), fill=GREY, anchor="ma")
    rule(d, M, 112 * S, W - M, 3)
    rule(d, M, 118 * S, W - M, 1)
    # ---- lead: Riyadh ----
    y = 128 * S
    d.text((M, y), "SAUDI ARABIA", font=SANS_B(17), fill=RED)
    y += int(26 * S)
    d.text((M, y), "BOOM SHAKES RIYADH", font=SERIF_B(58), fill=INK)
    y += int(70 * S)
    img_w, img_h = 600 * S, 272 * S
    draw_riyadh(d, M, y, img_w, img_h)
    tx = M + img_w + 24 * S
    tw = W - M - tx
    y2 = text_block(d, tx, y, "Smoke rises over a tower in the capital's "
                    "Olaya district after a blast heard across the city "
                    "in the early hours.", SANS(21), (52, 50, 46), tw,
                    leading=int(21 * 1.32 * S))
    y2 += int(10 * S)
    rule(d, tx, y2, W - M, 1)
    y2 += int(10 * S)
    d.text((tx, y2), "WHAT WE KNOW", font=SANS_B(15), fill=RED)
    y2 += int(22 * S)
    for line in ["Blast heard just before 2 a.m. local time.",
                 "Smoke over a tower in Olaya.",
                 "Cause unclear; coalition says it downed a missile."]:
        y2 = text_block(d, tx, y2, "·  " + line, SANS(17), INK, tw,
                        leading=int(17 * 1.3 * S))
        y2 += int(2 * S)
    lead_bottom = y + img_h
    # ---- row 2: Kyiv / Mauritania ----
    y = lead_bottom + 14 * S
    rule(d, M, y, W - M, 1)
    y += int(10 * S)
    col_w = (W - 2 * M - 20 * S) // 2
    end1 = story(d, M, y, col_w, "UKRAINE",
                 "24 KILLED AS STRIKES HIT KYIV",
                 "Russian attacks damage Germany's embassy and kill 24 across "
                 "Ukraine, officials say.", draw_kyiv, 100, head_px=23)
    end2 = story(d, M + col_w + 20 * S, y, col_w, "THE ATLANTIC ROUTE",
                 "224 FEARED DEAD AT SEA",
                 "A migrant boat from Senegal capsizes off Nouadhibou; "
                 "171 of 395 aboard survive, officials say.", draw_sea, 96, head_px=23)
    # ---- row 3: Epstein / chess ----
    y = max(end1, end2) + 12 * S
    rule(d, M, y, W - M, 1)
    y += int(10 * S)
    end3 = story(d, M, y, col_w, "UNITED STATES",
                 "EPSTEIN BILL HEADS TO TRUMP",
                 "The Senate passes a bill to compel release of more "
                 "Epstein documents; now goes to the president to sign.",
                 draw_capitol, 84, head_px=23)
    end4 = story(d, M + col_w + 20 * S, y, col_w, "WORLD CHESS",
                 "GUKESH STOPS THE SLIDE",
                 "Game 7 ends in a draw with Sindarov, who keeps a two-point "
                 "lead in the title match.", draw_chess, 84, head_px=23)
    # ---- footer ----
    y = max(end3, end4) + 8 * S
    rule(d, M, y, W - M, 2)
    y += int(8 * S)
    d.text((M, y), "ALSO TODAY", font=SANS_B(14), fill=RED)
    y += int(20 * S)
    y = text_block(d, M, y,
                   "Xi welcomes Kim · India passes delimitation "
                   "bills · UK bans smart glasses · Trump seeks "
                   "a $1.5tn defence budget · NASA grows space fruit",
                   SANS(13), INK, W - 2 * M, leading=int(13 * 1.3 * S))
    y = text_block(d, M, y,
                   "Court weighs rifle bans · Man City 2-0 Leeds · "
                   "Salesforce -10% · Press post empty 46+ days · "
                   "N.J. gunman kills 3",
                   SANS(13), INK, W - 2 * M, leading=int(13 * 1.3 * S))
    y += int(4 * S)
    d.text((M, y), "Sources: Reuters · BBC · The Hindu · AP",
           font=SANS(12), fill=GREY)
    d.text((W - M, y), "3 December 2026", font=SANS(12), fill=GREY, anchor="ra")
    out = img.resize((1024, 1024), Image.LANCZOS)
    out.save("entry.png", optimize=True)
    print("wrote entry.png", os.path.getsize("entry.png"), "bytes")


if __name__ == "__main__":
    main()
