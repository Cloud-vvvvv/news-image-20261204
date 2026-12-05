"""Build the Dec 4 2026 world-news image, v2 (1024x1024 PNG).

Fresh build in the style of the Dec 5 v2 entry: a fully illustrated
lead story, four illustrated news cards, one wide illustrated bottom
story, and a ticker strip. Deterministic: fixed text, fixed geometry,
no network, no timestamps, no randomness. Run: python3 build_image_v2.py
-> entry-v2.png  (Pillow only).
"""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (18, 24, 38)
NAVY = (18, 35, 63)
NAVY2 = (28, 52, 88)
RED = (178, 34, 34)
GOLD = (201, 162, 39)
GOLD_L = (232, 196, 90)
TEAL = (38, 90, 86)
TEAL_L = (214, 232, 228)
GREY = (90, 96, 108)
BODY = (50, 56, 70)
CARD = (255, 252, 246)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, color, max_w, leading=None):
    lh = leading or int(fnt.size * 1.28)
    for ln in wrap(draw, text, fnt, max_w):
        draw.text((x, y), ln, font=fnt, fill=color)
        y += lh
    return y


def pill(draw, x, y, text, fill, fg=(255, 255, 255), size=17):
    fnt = font(SANS_B, size)
    tw = draw.textlength(text, font=fnt)
    draw.rounded_rectangle([x, y, x + tw + 22, y + 28], radius=14, fill=fill)
    draw.text((x + 11, y + 4), text, font=fnt, fill=fg)
    return x + tw + 22


def burst(draw, cx, cy, r1, r2, n=14, color=(232, 126, 32)):
    pts = []
    for i in range(n * 2):
        r = r1 if i % 2 == 0 else r2
        a = math.pi * i / n
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    draw.polygon(pts, fill=color)


def cloud(draw, x, y, s, color=(220, 226, 235)):
    draw.ellipse([x, y, x + 52 * s, y + 20 * s], fill=color)
    draw.ellipse([x + 14 * s, y - 10 * s, x + 52 * s, y + 14 * s], fill=color)
    draw.ellipse([x + 34 * s, y - 4 * s, x + 66 * s, y + 16 * s], fill=color)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------- masthead ----------
d.rectangle([0, 0, W, 118], fill=NAVY)
d.text((28, 14), "THE WORLD  •  IN ONE PICTURE", font=font(SANS_B, 20), fill=GOLD_L)
d.text((28, 40), "4 DECEMBER 2026", font=font(SERIF_B, 56), fill=(247, 243, 234))
d.text((28, 96), "Friday  •  The day's world news, summed up in a single image",
       font=font(SANS, 18), fill=(200, 208, 220))
_rt = "9 STORIES  •  1 DAY"
d.text((996 - d.textlength(_rt, font=font(SANS_B, 20)), 92), _rt,
       font=font(SANS_B, 20), fill=GOLD_L)
d.rectangle([0, 118, W, 124], fill=GOLD)

# ---------- lead: Sarov blast ----------
d.rounded_rectangle([28, 138, 996, 392], radius=10, fill=NAVY)
d.rounded_rectangle([28, 138, 560, 392], radius=10, fill=NAVY)
d.rectangle([28, 330, 560, 392], fill=NAVY)  # square off the split
pill(d, 48, 156, "RUSSIA  •  LEAD STORY", RED)
para(d, 48, 196, "Blast kills 5 at Russia's nuclear arms lab",
     font(SERIF_B, 34), (247, 243, 234), 480, leading=42)
para(d, 48, 294, "Five staff died in a fire at the Federal Nuclear Centre in Sarov, "
     "after a gunpowder charge went off.",
     font(SANS, 18), (200, 208, 220), 480, leading=24)
pill(d, 48, 352, "NO RADIATION RELEASED", GOLD, fg=INK, size=16)

# lead illustration: factory under a night sky, explosion burst, smoke
d.rectangle([560, 138, 996, 392], fill=(24, 44, 74))
d.ellipse([880, 158, 946, 224], fill=(232, 196, 90))       # low sun / moon
d.ellipse([896, 174, 930, 208], fill=(247, 220, 140))
cloud(d, 600, 168, 1.0, color=(150, 165, 190))
cloud(d, 700, 150, 0.8, color=(150, 165, 190))
# factory silhouettes
d.rectangle([600, 300, 700, 392], fill=(12, 22, 40))
d.rectangle([712, 270, 800, 392], fill=(16, 28, 50))
d.rectangle([812, 310, 880, 392], fill=(12, 22, 40))
d.rectangle([636, 250, 652, 302], fill=(12, 22, 40))       # chimneys
d.rectangle([748, 220, 766, 272], fill=(16, 28, 50))
d.rectangle([828, 268, 842, 312], fill=(12, 22, 40))
for wx in (616, 648, 728, 760, 828, 856):
    d.rectangle([wx, 318, wx + 14, 336], fill=(232, 196, 90))
# explosion burst above the factory
burst(d, 700, 252, 58, 26, color=(232, 126, 32))
burst(d, 700, 252, 38, 16, color=(240, 190, 60))
d.ellipse([682, 234, 718, 270], fill=(90, 40, 20))
# smoke
d.ellipse([760, 196, 830, 232], fill=(120, 128, 140))
d.ellipse([800, 180, 862, 212], fill=(150, 158, 170))
d.ellipse([660, 186, 716, 214], fill=(120, 128, 140))
# ground line
d.rectangle([560, 388, 996, 392], fill=(12, 22, 40))

# ---------- middle cards 2x2 ----------
def card(x, y, w, h, thumb_bg):
    d.rounded_rectangle([x, y, x + w, y + h], radius=10, outline=(200, 192, 172), width=2, fill=CARD)
    d.rounded_rectangle([x + 14, y + 14, x + 98, y + 98], radius=8, fill=thumb_bg)
    return x + 112, y + 14


def big_number(x, y, text, color):
    fnt = font(SERIF_B, 34)
    d.text((x - d.textlength(text, font=fnt), y), text, font=fnt, fill=color)


CW, CH, GX, GY = 474, 156, 20, 16
Y0 = 406

# --- Papua ---
cx, cy = card(28, Y0, CW, CH, (246, 220, 216))
# people icons (inside the Papua thumb: x 42..112, y 420..504)
for px, py, s, col in [(54, 438, 1.0, RED), (80, 450, 0.8, (150, 40, 40)), (66, 466, 0.7, (190, 70, 60))]:
    d.ellipse([px, py, px + 20 * s, py + 20 * s], fill=col)
    d.pieslice([px - 4 * s, py + 18 * s, px + 24 * s, py + 44 * s], 180, 360, fill=col)
pill(d, cx, cy, "ASIA  •  PAPUA", RED, size=15)
big_number(28 + CW - 14, cy - 4, "62", RED)
para(d, cx, cy + 34, "Papua unrest: death toll rises", font(SERIF_B, 23), INK, 330, leading=27)
para(d, cx, cy + 88, "39 dead in Wamena; 69 hurt, 11,111 displaced after Dec 1 anniversary riots.",
     font(SANS, 16), BODY, 330, leading=21)

# --- Gaza ---
cx, cy = card(522, Y0, CW, CH, (214, 232, 228))
# dove: white body + wing + olive branch
d.ellipse([540, 452, 596, 478], fill=(255, 255, 255))
d.polygon([(592, 460), (622, 446), (596, 472)], fill=(255, 255, 255))
d.ellipse([588, 444, 606, 460], fill=(255, 255, 255))
d.polygon([(540, 448), (566, 428), (572, 452)], fill=(230, 238, 235))
d.ellipse([598, 448, 603, 453], fill=INK)
d.arc([540, 486, 610, 506], 200, 340, fill=(90, 140, 80), width=3)
for lx, ly in [(552, 492), (568, 496), (584, 494)]:
    d.ellipse([lx, ly, lx + 8, ly + 5], fill=(90, 140, 80))
pill(d, cx, cy, "GAZA", TEAL, size=15)
big_number(522 + CW - 14, cy - 4, "30–60 DAYS", TEAL)
para(d, cx, cy + 34, "Gaza force 'could enter within a month'", font(SERIF_B, 23), INK, 330, leading=27)
para(d, cx, cy + 88, "Board of Peace chief tells AP a force could deploy in 30–60 days, from Rafah.",
     font(SANS, 16), BODY, 330, leading=21)

# --- Europe: fake transcript ---
cx, cy = card(28, Y0 + CH + GY, CW, CH, (233, 228, 216))
d.rectangle([44, 592, 92, 652], fill=(255, 255, 255), outline=GREY, width=2)
for i, ly in enumerate((602, 614, 626, 638)):
    d.line([50, ly, 86 - i * 6, ly], fill=GREY, width=3)
d.line([48, 596, 88, 648], fill=RED, width=5)
d.line([88, 596, 48, 648], fill=RED, width=5)
pill(d, cx, cy, "EUROPE", RED, size=15)
big_number(28 + CW - 14, cy - 4, "FAKE", RED)
para(d, cx, cy + 34, "Kremlin transcript branded a fake", font(SERIF_B, 23), INK, 330, leading=27)
para(d, cx, cy + 88, "London and Paris dismiss the purported Burnham–Macron call as fake.",
     font(SANS, 16), BODY, 330, leading=21)

# --- Middle East: naval strike ---
cx, cy = card(522, Y0 + CH + GY, CW, CH, (214, 224, 238))
# sea + ship + missile arc
d.rectangle([536, 648, 608, 668], fill=(150, 180, 210))
d.polygon([(544, 648), (560, 620), (560, 648)], fill=(30, 50, 80))
d.rectangle([560, 626, 596, 648], fill=(30, 50, 80))
d.rectangle([580, 606, 586, 628], fill=(30, 50, 80))
d.arc([536, 596, 610, 640], 200, 330, fill=GOLD, width=3)
d.ellipse([598, 596, 608, 606], fill=(232, 126, 32))
for wy in (656, 664):
    d.arc([536, wy, 608, wy + 12], 0, 180, fill=(120, 150, 180), width=2)
pill(d, cx, cy, "MIDDLE EAST", (120, 60, 20), size=15)
big_number(522 + CW - 14, cy - 4, "4 KILLED", (120, 60, 20))
para(d, cx, cy + 34, "Houthi strike kills Syria navy chief", font(SERIF_B, 23), INK, 330, leading=27)
para(d, cx, cy + 88, "Navy commander and three officers die at a Saudi base, officials tell AP.",
     font(SANS, 16), BODY, 330, leading=21)

# ---------- bottom wide: Venezuela ----------
BY = Y0 + 2 * CH + 2 * GY + 4  # 758
d.rounded_rectangle([28, BY, 996, BY + 158], radius=10, outline=(170, 200, 195), width=2, fill=TEAL_L)
pill(d, 48, BY + 14, "AMERICAS  •  VENEZUELA", TEAL, size=15)
para(d, 48, BY + 50, "González returns home from exile",
     font(SERIF_B, 28), INK, 580, leading=34)
para(d, 48, BY + 92, "Edmundo González, widely recognised as the winner of Venezuela's 2024 "
     "election, lands near Caracas after 27 months in Spain.",
     font(SANS, 17), BODY, 560, leading=22)
# illustration: plane landing, runway, welcoming crowd
d.rectangle([640, BY + 14, 976, BY + 136], fill=(226, 238, 234))
cloud(d, 680, BY + 30, 0.9, color=(255, 255, 255))
cloud(d, 820, BY + 22, 0.7, color=(255, 255, 255))
# plane (gold, side view, descending to the runway)
d.rounded_rectangle([700, BY + 66, 880, BY + 88], radius=11, fill=GOLD)
d.polygon([(860, BY + 66), (902, BY + 74), (860, BY + 88)], fill=GOLD)
d.polygon([(716, BY + 66), (742, BY + 44), (758, BY + 66)], fill=GOLD)
d.polygon([(800, BY + 88), (830, BY + 104), (812, BY + 104)], fill=(180, 140, 30))
for wx in (760, 782, 804, 826):
    d.ellipse([wx, BY + 72, wx + 8, BY + 80], fill=(255, 255, 255))
# runway
d.rectangle([640, BY + 108, 976, BY + 118], fill=(90, 96, 108))
for i in range(6):
    d.rectangle([660 + i * 56, BY + 112, 684 + i * 56, BY + 114], fill=(255, 255, 255))
# crowd
for i, cxp in enumerate(range(680, 960, 26)):
    col = (RED if i % 3 == 0 else TEAL if i % 3 == 1 else GOLD)
    d.ellipse([cxp, BY + 122, cxp + 10, BY + 132], fill=col)
    d.pieslice([cxp - 2, BY + 130, cxp + 12, BY + 140], 180, 360, fill=col)

# ---------- ticker + footer ----------
d.rectangle([0, 928, W, 962], fill=NAVY)
d.text((28, 938), "ALSO:  Storm kills at least 3 in California–Tijuana  •  Sydney bakes at 39°C  •  Nepal declares 3,915 flood missing dead",
       font=font(SANS, 16), fill=(220, 226, 235))
d.text((28, 976), "Sources: AP  •  Reuters  •  CNN  •  Le Monde  •  The Guardian  —  4 Dec 2026",
       font=font(SANS, 15), fill=GREY)

img.save("entry-v2.png", optimize=True)
print("saved entry-v2.png", img.size)
