import os
from PIL import Image, ImageDraw, ImageFont

W = 1024
H = 1024
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

PAPER = (247, 243, 234)
INK = (20, 20, 24)
NAVY = (20, 38, 74)
GOLD = (201, 162, 39)
TEAL = (14, 94, 96)
RUST = (178, 58, 32)
CREAM = (255, 251, 240)
GREY = (90, 90, 96)
LINE = (200, 192, 172)

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, fnt, width):
    words = text.split()
    lines = []
    cur = ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def para(draw, x, y, text, fnt, color, width, leading):
    lines = wrap(draw, text, fnt, width)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=color)
        y += leading
    return y

def kicker(draw, x, y, text, color):
    f = font(BOLD, 19)
    draw.text((x, y), text.upper(), font=f, fill=color)
    return y + 26

def panel(draw, x, y, w, h, accent):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=10, fill=CREAM, outline=LINE, width=2)
    draw.rectangle([x, y, x + w, y + 6], fill=accent)

def chessboard(draw, x, y, s):
    for r in range(8):
        for c in range(8):
            col = (235, 228, 210) if (r + c) % 2 == 0 else (40, 48, 66)
            draw.rectangle([x + c * s, y + r * s, x + (c + 1) * s, y + (r + 1) * s], fill=col)
    draw.rectangle([x, y, x + 8 * s, y + 8 * s], outline=INK, width=2)

def king(draw, cx, cy, s):
    draw.ellipse([cx - s * 0.32, cy - s * 0.28, cx + s * 0.32, cy + s * 0.28], fill=(250, 250, 246), outline=INK, width=2)
    draw.rectangle([cx - s * 0.05, cy - s * 0.62, cx + s * 0.05, cy - s * 0.2], fill=(250, 250, 246), outline=INK, width=2)
    draw.rectangle([cx - s * 0.22, cy - s * 0.45, cx + s * 0.22, cy - s * 0.35], fill=(250, 250, 246), outline=INK, width=2)
    draw.polygon([(cx - s * 0.28, cy + s * 0.26), (cx + s * 0.28, cy + s * 0.26), (cx + s * 0.42, cy + s * 0.62), (cx - s * 0.42, cy + s * 0.62)], fill=(250, 250, 246), outline=INK, width=2)

def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 116], fill=NAVY)
    d.rectangle([0, 116, W, 122], fill=GOLD)
    d.text((28, 18), "THE WORLD TODAY", font=font(BOLD, 62), fill=(255, 255, 255))
    d.text((28, 84), "Saturday, 5 December 2026", font=font(BOLD, 28), fill=GOLD)
    d.text((742, 30), "ONE DAY", font=font(BOLD, 26), fill=(255, 255, 255))
    d.text((742, 62), "SIX STORIES", font=font(BOLD, 26), fill=GOLD)
    d.text((742, 94), "FROM EVERY CORNER", font=font(REG, 18), fill=(200, 208, 224))
    hx, hy, hw, hh = 14, 134, 996, 274
    panel(d, hx, hy, hw, hh, NAVY)
    bx, by = hx + 18, hy + 18
    bw, bh = 400, 238
    d.rectangle([bx, by, bx + bw, by + bh], fill=(28, 52, 96))
    d.polygon([(bx + 30, by + 78), (bx + 200, by + 18), (bx + 370, by + 78)], fill=(232, 220, 196))
    d.rectangle([bx + 52, by + 78, bx + 348, by + 92], fill=(232, 220, 196))
    for i in range(6):
        cx = bx + 72 + i * 52
        d.rectangle([cx, by + 92, cx + 22, by + 196], fill=(245, 240, 224))
    d.rectangle([bx + 40, by + 196, bx + 360, by + 210], fill=(232, 220, 196))
    d.rectangle([bx + 24, by + 210, bx + 376, by + 226], fill=(201, 162, 39))
    d.rectangle([bx + 8, by + 226, bx + 392, by + 238], fill=(232, 220, 196))
    tx = hx + 448
    ty = hy + 22
    ty = kicker(d, tx, ty, "United States  ·  Washington", NAVY)
    ty = para(d, tx, ty + 2, "Judge lets Trump close the Kennedy Center, but not demolish it", font(BOLD, 33), INK, 540, 40)
    ty = para(d, tx, ty + 8, "A federal judge allows the two-year closure and renovation, but keeps the ban on demolition and on renaming it after the president.", font(REG, 21), (52, 52, 58), 540, 28)
    y2 = 422
    ph = 250
    px, pw = 14, 488
    panel(d, px, y2, pw, ph, RUST)
    ix, iy = px + 16, y2 + 16
    d.rectangle([ix, iy, ix + 130, iy + 84], fill=(16, 42, 80))
    d.rectangle([ix + 18, iy + 14, ix + 112, iy + 70], fill=(28, 52, 96), outline=GOLD, width=3)
    d.text((ix + 48, iy + 30), "AI", font=font(BOLD, 30), fill=(255, 255, 255))
    d.line([ix + 150, iy + 80, ix + 200, iy + 40, ix + 250, iy + 55, ix + 300, iy + 12], fill=(34, 139, 34), width=5)
    d.polygon([(ix + 300, iy + 12), (ix + 282, iy + 12), (ix + 300, iy + 30)], fill=(34, 139, 34))
    ty = y2 + 110
    ty = kicker(d, px + 16, ty, "United States  ·  Arizona", RUST)
    ty = para(d, px + 16, ty + 2, "Trump touts AI jobs and backs Nvidia chief Huang", font(BOLD, 25), INK, 456, 29)
    para(d, px + 16, ty + 4, "The president pitches AI-driven jobs in Arizona after a tough week for Nvidia.", font(REG, 19), (52, 52, 58), 456, 24)
    qx = 522
    panel(d, qx, y2, pw, ph, (120, 20, 20))
    ix, iy = qx + 16, y2 + 16
    d.rectangle([ix, iy, ix + 456, iy + 84], fill=(30, 28, 34))
    d.polygon([(ix + 210, iy + 6), (ix + 232, iy + 28), (ix + 258, iy + 10), (ix + 252, iy + 34), (ix + 280, iy + 30), (ix + 258, iy + 46), (ix + 268, iy + 70), (ix + 240, iy + 56), (ix + 226, iy + 78), (ix + 214, iy + 54), (ix + 188, iy + 68), (ix + 196, iy + 46), (ix + 168, iy + 48), (ix + 190, iy + 32), (ix + 168, iy + 26), (ix + 194, iy + 16)], fill=(255, 122, 26))
    d.ellipse([ix + 22, iy + 18, ix + 86, iy + 78], fill=(255, 255, 255))
    d.text((ix + 40, iy + 30), "5", font=font(BOLD, 40), fill=(178, 58, 32))
    d.text((ix + 300, iy + 24), "SAROV", font=font(BOLD, 34), fill=(255, 255, 255))
    d.text((ix + 300, iy + 58), "NO LEAK", font=font(BOLD, 18), fill=(255, 190, 120))
    ty = y2 + 110
    ty = kicker(d, qx + 16, ty, "Russia  ·  Sarov", (120, 20, 20))
    ty = para(d, qx + 16, ty + 2, "Blast at nuclear research centre kills five", font(BOLD, 25), INK, 456, 29)
    para(d, qx + 16, ty + 4, "A gunpowder charge detonates at the secretive Sarov site. No radiation is released.", font(REG, 19), (52, 52, 58), 456, 24)
    y3 = 686
    ph3 = 244
    pw3 = 322
    panel(d, 14, y3, pw3, ph3, TEAL)
    ix, iy = 30, y3 + 14
    d.rectangle([ix, iy, ix + 290, iy + 78], fill=(226, 238, 232))
    d.polygon([(ix + 120, iy + 6), (ix + 170, iy + 6), (ix + 145, iy + 30)], fill=TEAL)
    d.ellipse([ix + 128, iy + 22, ix + 162, iy + 56], fill=TEAL)
    for i in range(4):
        cx = ix + 52 + i * 46
        d.rectangle([cx, iy + 34, cx + 12, iy + 70], fill=TEAL)
    d.rectangle([ix + 40, iy + 70, ix + 250, iy + 78], fill=TEAL)
    ty = y3 + 104
    ty = kicker(d, 30, ty, "India  ·  New Delhi", TEAL)
    ty = para(d, 30, ty + 2, "Parliament passes women's quota bills", font(BOLD, 23), INK, 290, 28)
    para(d, 30, ty + 4, "Rajya Sabha clears 33% women's reservation.", font(REG, 18), (52, 52, 58), 290, 24)
    mx = 351
    panel(d, mx, y3, pw3, ph3, (176, 110, 0))
    ix, iy = mx + 16, y3 + 14
    d.rectangle([ix, iy, ix + 290, iy + 78], fill=(255, 238, 200))
    d.ellipse([ix + 18, iy + 10, ix + 78, iy + 70], fill=(255, 170, 40))
    for k in range(5):
        d.arc([ix + 10 + k * 4, iy + 4 + k * 4, ix + 86 - k * 4, iy + 76 - k * 4], 200, 340, fill=(255, 170, 40), width=3)
    for r in range(3):
        yy = iy + 58 + r * 0
        d.line([ix + 100, iy + 22 + r * 20, ix + 130, iy + 12 + r * 20, ix + 160, iy + 22 + r * 20, ix + 190, iy + 12 + r * 20, ix + 220, iy + 22 + r * 20, ix + 250, iy + 12 + r * 20, ix + 280, iy + 22 + r * 20], fill=(14, 94, 96), width=4)
    ty = y3 + 104
    ty = kicker(d, mx + 16, ty, "Climate  ·  Worldwide", (176, 110, 0))
    ty = para(d, mx + 16, ty + 2, "Record El Nino to persist into 2027", font(BOLD, 23), INK, 290, 28)
    para(d, mx + 16, ty + 4, "WMO: the supersized El Nino runs into 2027.", font(REG, 18), (52, 52, 58), 290, 24)
    rx = 688
    panel(d, rx, y3, pw3, ph3, NAVY)
    ix, iy = rx + 16, y3 + 14
    d.rectangle([ix, iy, ix + 290, iy + 78], fill=(240, 236, 226))
    chessboard(d, ix + 14, iy + 7, 8)
    king(d, ix + 122, iy + 44, 22)
    d.text((ix + 196, iy + 14), "GAME 9", font=font(BOLD, 24), fill=NAVY)
    d.text((ix + 196, iy + 44), "DRAW", font=font(BOLD, 24), fill=RUST)
    ty = y3 + 104
    ty = kicker(d, rx + 16, ty, "Sport  ·  Geneva", NAVY)
    ty = para(d, rx + 16, ty + 2, "Gukesh draws Game 9 in Geneva", font(BOLD, 23), INK, 290, 28)
    para(d, rx + 16, ty + 4, "Sindarov still leads the title match 5.5-3.5.", font(REG, 18), (52, 52, 58), 290, 24)
    d.rectangle([0, 944, W, H], fill=NAVY)
    d.text((28, 956), "ALSO TODAY:  Papua toll 62  ·  Gaza camps flooded  ·  US flu surging", font=font(BOLD, 20), fill=(255, 255, 255))
    d.text((28, 984), "Sources: AP  ·  Reuters  ·  Al Jazeera  ·  WMO  ·  The Hindu   —   The World Today, 5 December 2026", font=font(REG, 17), fill=(200, 208, 224))
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print(out)

if __name__ == "__main__":
    main()
