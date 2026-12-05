#!/usr/bin/env python3
"""Render the Sunday 6 December 2026 front page (local only, uses Pillow).
The submitted program is main.py (stdlib only), which copies entry.png to /output.
"""
from PIL import Image, ImageDraw, ImageFont
import textwrap

W = H = 1024
BG = (247, 243, 232)
INK = (18, 18, 18)
RED = (178, 34, 34)
BLUE = (28, 74, 138)
TEAL = (0, 105, 110)
GOLD = (184, 134, 11)
GREY = (90, 90, 90)
CARD = (255, 253, 247)
LINE = (40, 40, 40)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def F(path, size):
    return ImageFont.truetype(path, size)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

def wrap(text, font, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def draw_text(x, y, text, font, fill=INK, max_w=900, leading=None, align="left"):
    if leading is None:
        leading = int(font.size * 1.25)
    lines = wrap(text, font, max_w)
    for ln in lines:
        if align == "center":
            tw = d.textlength(ln, font=font)
            d.text((x + (max_w - tw) / 2, y), ln, font=font, fill=fill)
        else:
            d.text((x, y), ln, font=font, fill=fill)
        y += leading
    return y

def card(x, y, w, h, fill=CARD):
    d.rounded_rectangle([x, y, x + w, y + h], radius=10, fill=fill, outline=LINE, width=2)

def kicker(x, y, text, color=RED):
    d.rectangle([x, y, x + 8, y + 16], fill=color)
    d.text((x + 14, y), text.upper(), font=F(SANS_B, 13), fill=color)
    return y + 22

def source_line(x, y, text):
    d.text((x, y), text, font=F(SANS_B, 12), fill=GREY)

# ---------- Masthead ----------
d.rectangle([0, 0, W, 112], fill=INK)
d.text((512, 10), "THE SUNDAY WORLD", font=F(SERIF_B, 52), fill=(255, 255, 255), anchor="ma")
d.text((512, 74), "Sunday 6 December 2026  (UTC)   •   Early edition — news as reported by 18:00 UTC   •   One page, one day",
       font=F(SANS_B, 15), fill=(255, 214, 90), anchor="ma")
d.rectangle([0, 112, W, 118], fill=RED)

# ---------- Lead story: Israel deadline ----------
LX, LY, LW, LH = 16, 128, 992, 240
card(LX, LY, LW, LH)
# illustration box right
IX, IY, IW, IH = 700, LY + 14, 292, 168
d.rounded_rectangle([IX, IY, IX + IW, IY + IH], radius=8, fill=(214, 231, 248), outline=LINE, width=2)
# parliament building
bx, by = IX + 36, IY + 78
d.rectangle([bx, by, bx + 150, by + 62], fill=(245, 245, 240), outline=INK, width=2)
d.polygon([(bx - 8, by), (bx + 75, by - 34), (bx + 158, by)], fill=BLUE, outline=INK)
for i in range(5):
    cx = bx + 16 + i * 28
    d.rectangle([cx, by + 14, cx + 10, by + 50], fill=BLUE)
d.rectangle([bx + 62, by + 34, bx + 88, by + 62], fill=INK)
# clock
cx, cy, r = IX + 238, IY + 52, 34
d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255), outline=RED, width=4)
d.line([cx, cy, cx, cy - 22], fill=INK, width=3)
d.line([cx, cy, cx + 16, cy + 8], fill=INK, width=3)
d.text((IX + 196, IY + 96), "DEADLINE\nTODAY", font=F(SANS_B, 15), fill=RED, align="center")
d.text((IX + 10, IY + IH + 4), "Illustration: parliament and the Sunday clock.", font=F(SANS, 11), fill=GREY)

y = kicker(LX + 16, LY + 12, "Lead story  •  Middle East", RED)
y = draw_text(LX + 16, y, "Deadline day in Jerusalem: Eisenkot must form a government",
              F(SERIF_B, 29), max_w=660, leading=35)
y += 4
y = draw_text(LX + 16, y,
    "Gadi Eisenkot's 28-day mandate from President Isaac Herzog expires today, Sunday 6 December. "
    "His signed deals still leave him short of 61 seats in the 120-seat Knesset to replace caretaker PM Benjamin Netanyahu. "
    "Herzog may grant up to 14 more days, to about 20 December.",
    F(SANS, 16), max_w=660, leading=21)
source_line(LX + 16, LY + LH - 26, "Source: Reuters / AP  •  6 December 2026   •   Background: mandate given 8 Nov; Bennett deal 1 Dec")

# ---------- Four middle cards ----------
cards = [
    {
        "kicker": "Africa  •  Election",
        "color": BLUE,
        "head": "Gambia awaits Sunday-night result",
        "body": "President Adama Barrow seeks a third term. Voting was Saturday 5 December: 1,146,474 voters, 7 candidates including Darboe, Bensouda and first woman candidate Isatou Touray. Results are expected tonight.",
        "src": "Source: Reuters  •  6 December 2026",
        "kind": "gambia",
        "cap": "Marble voting drum.",
    },
    {
        "kicker": "Gulf  •  War",
        "color": RED,
        "head": "Hormuz jet probe: pilot safe, cause disputed",
        "body": "A US F-16 went down near the Strait of Hormuz on Friday 4 December. CENTCOM: pilot ejected near Oman, rescued by a drone boat, in good condition. A US official cites a likely missile; Iran gave conflicting accounts Saturday.",
        "src": "Source: Reuters / CENTCOM  •  6 December 2026",
        "kind": "hormuz",
        "cap": "Jet and rescue boat.",
    },
    {
        "kicker": "South Asia  •  Hostages",
        "color": TEAL,
        "head": "Hostage operation continues at Reko Diq mine",
        "body": "Militants attacked Barrick's copper-gold camp in Chagai early Saturday 5 December, killing five. Officials: 950+ brought to safety, about two dozen hostages still held, including at least two Australians.",
        "src": "Source: AP / Reuters  •  6 December 2026",
        "kind": "mine",
        "cap": "Desert mine, Balochistan.",
    },
    {
        "kicker": "Sport  •  Chess",
        "color": GOLD,
        "head": "Chess: Gukesh faces must-win Game 10 today",
        "body": "Challenger Javokhir Sindarov leads champion Gukesh Dommaraju 5.5–3.5 after Friday's Game 9 draw; Saturday was a rest day. Game 10 today, 15:00 CET in Geneva — first to 7.5 wins the 14-game match.",
        "src": "Source: Chess.com / FIDE  •  6 December 2026",
        "kind": "chess",
        "cap": "The board in Geneva.",
    },
]

def illus(kind, x, y, w, h):
    d.rounded_rectangle([x, y, x + w, y + h], radius=6, outline=LINE, width=2, fill=(238, 240, 235))
    if kind == "gambia":
        d.rectangle([x, y, x + w, y + h], fill=(255, 240, 200))
        # drum with slot and marble
        d.rounded_rectangle([x + 52, y + 26, x + 108, y + 74], radius=8, fill=BLUE, outline=INK, width=2)
        d.rectangle([x + 66, y + 34, x + 94, y + 40], fill=(255, 255, 255))
        d.ellipse([x + 72, y + 10, x + 88, y + 26], fill=(255, 255, 255), outline=INK, width=2)
        d.text((x + 64, y + 48), "VOTE", font=F(SANS_B, 12), fill=(255, 255, 255))
        # voters, either side of the drum
        for vx, c in [(x + 16, (200, 60, 60)), (x + 120, (90, 60, 160))]:
            d.ellipse([vx, y + 58, vx + 16, y + 74], fill=c)
            d.rectangle([vx + 2, y + 74, vx + 14, y + 94], fill=c)
    elif kind == "hormuz":
        d.rectangle([x, y, x + w, y + h], fill=(180, 215, 240))
        d.rectangle([x, y + h - 34, x + w, y + h], fill=(30, 110, 170))
        # jet, top view: nose right, swept wings, tail fins
        d.polygon([(x + 138, y + 40), (x + 92, y + 34), (x + 30, y + 36), (x + 30, y + 44), (x + 92, y + 46)], fill=(55, 60, 75), outline=INK)
        d.polygon([(x + 84, y + 36), (x + 58, y + 14), (x + 48, y + 14), (x + 66, y + 38)], fill=(55, 60, 75), outline=INK)
        d.polygon([(x + 84, y + 44), (x + 58, y + 66), (x + 48, y + 66), (x + 66, y + 42)], fill=(55, 60, 75), outline=INK)
        d.polygon([(x + 34, y + 37), (x + 20, y + 28), (x + 20, y + 52), (x + 34, y + 43)], fill=(55, 60, 75), outline=INK)
        d.ellipse([x + 104, y + 36, x + 122, y + 44], fill=(180, 220, 255))
        # drone boat
        d.polygon([(x + 52, y + h - 26), (x + 104, y + h - 26), (x + 94, y + h - 14), (x + 62, y + h - 14)], fill=(240, 240, 240), outline=INK)
        d.rectangle([x + 72, y + h - 38, x + 84, y + h - 26], fill=RED)
    elif kind == "mine":
        d.rectangle([x, y, x + w, y + h], fill=(250, 225, 180))
        d.polygon([(x, y + h), (x + 60, y + 30), (x + 120, y + h)], fill=(170, 120, 80), outline=INK)
        d.polygon([(x + 70, y + h), (x + 125, y + 48), (x + w, y + h)], fill=(140, 95, 60), outline=INK)
        d.rectangle([x + 58, y + h - 34, x + 92, y + h - 6], fill=(50, 40, 30))
        d.ellipse([x + 108, y + 16, x + 132, y + 40], fill=(255, 180, 40), outline=INK)
    elif kind == "chess":
        sq = 18
        ox, oy = x + 28, y + 14
        for r in range(4):
            for c in range(6):
                col = (240, 230, 200) if (r + c) % 2 == 0 else (110, 80, 50)
                d.rectangle([ox + c * sq, oy + r * sq, ox + (c + 1) * sq, oy + (r + 1) * sq], fill=col)
        # king piece
        kx, ky = ox + 42, oy + 18
        d.polygon([(kx, ky + 30), (kx + 8, ky + 8), (kx + 16, ky + 30)], fill=INK)
        d.rectangle([kx + 6, ky, kx + 10, ky + 10], fill=INK)
        d.rectangle([kx - 2, ky + 30, kx + 18, ky + 36], fill=INK)
        # pawn white
        px, py = ox + 78, oy + 44
        d.ellipse([px, py, px + 14, py + 14], fill=(255, 255, 255), outline=INK, width=2)
        d.polygon([(px, py + 28), (px + 7, py + 14), (px + 14, py + 28)], fill=(255, 255, 255), outline=INK)

MY = LY + LH + 12
CW, CH = 490, 194
for i, c in enumerate(cards):
    cx = 16 + (i % 2) * (CW + 12)
    cy = MY + (i // 2) * (CH + 12)
    card(cx, cy, CW, CH)
    illus(c["kind"], cx + CW - 162, cy + 12, 150, 100)
    d.text((cx + CW - 162, cy + 116), c["cap"], font=F(SANS, 11), fill=GREY)
    yy = kicker(cx + 12, cy + 10, c["kicker"], c["color"])
    yy = draw_text(cx + 12, yy, c["head"], F(SERIF_B, 19), max_w=312, leading=23)
    yy += 2
    yy = draw_text(cx + 12, yy, c["body"], F(SANS, 13), max_w=312, leading=17)
    source_line(cx + 12, cy + CH - 22, c["src"])

# ---------- Marathon wide card ----------
BY = MY + 2 * (CH + 12)
card(16, BY, 992, 134)
# runners illustration right
RX, RY = 760, BY + 12
d.rounded_rectangle([RX, RY, RX + 232, RY + 84], radius=6, fill=(220, 240, 220), outline=LINE, width=2)
for i, col in enumerate([(200, 40, 40), (30, 90, 180), (230, 140, 0)]):
    rx = RX + 36 + i * 62
    ry = RY + 26
    d.ellipse([rx, ry, rx + 16, ry + 16], fill=col)
    d.line([rx + 8, ry + 16, rx + 4, ry + 38], fill=col, width=5)
    d.line([rx + 4, ry + 38, rx - 8, ry + 56], fill=col, width=4)
    d.line([rx + 4, ry + 38, rx + 18, ry + 52], fill=col, width=4)
    d.line([rx + 6, ry + 24, rx + 22, ry + 32], fill=col, width=4)
d.line([RX + 10, RY + 68, RX + 222, RY + 68], fill=INK, width=3)
d.text((RX, RY + 88), "Illustration: Sunday's two big city races.", font=F(SANS, 11), fill=GREY)

yy = kicker(32, BY + 10, "Sport  •  Athletics — today", TEAL)
yy = draw_text(32, yy, "Marathon Sunday: Shanghai and Valencia chase fast times",
               F(SERIF_B, 21), max_w=700, leading=25)
yy = draw_text(32, yy + 2,
    "Shanghai: defending champion Brigid Kosgei (PB 2:14:04) faces Megertu Alemu (2:16:34). "
    "Valencia: Fotyen Tesfay (2:10:51) and defending champion Joyciline Jepkosgei (2:14:00) headline; Agnes Ngetich debuts. Target: the 2:09:56 world record.",
    F(SANS, 14), max_w=700, leading=18)
source_line(32, BY + 114, "Source: My BEST Runs race previews  •  6 December 2026")

# ---------- Background strip ----------
FY = BY + 146
d.rounded_rectangle([16, FY, 1008, FY + 70], radius=8, fill=(30, 30, 30))
d.text((28, FY + 6), "BACKGROUND — earlier this week (not today's news):", font=F(SANS_B, 12), fill=(255, 214, 90))
bg = ("4 Dec: Trump names UN envoy Mike Waltz White House press secretary from 1 Jan (Reuters).   "
      "4 Dec: John Bolton sentenced to 6 months + $2.25m fine (AP).   "
      "4–5 Dec: Fujian Jikeng tunnel truck fire kills 26 (CCTV/Xinhua).   "
      "3 Dec: UNESCO extends Henna inscription to India — its 17th element (PIB).")
yy = FY + 28
for ln in wrap(bg, F(SANS, 12), 960):
    d.text((28, yy), ln, font=F(SANS, 12), fill=(255, 255, 255))
    yy += 17

# Quantise to a 256-colour palette: same look, much smaller file (size is the tie-break).
img.quantize(colors=256, method=Image.MEDIANCUT).save("entry.png", optimize=True)
print("saved entry.png")
