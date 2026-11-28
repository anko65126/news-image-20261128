"""Draw the front page for Saturday 28 November 2026.

The page is built from a small list of story records: a lead story
with a picture panel, two rows of two stories each, and a footer
strip with the day's remaining headlines. Everything is drawn with
Pillow, so re-running this script always produces identical bytes.
"""

import math
import os

from PIL import Image, ImageDraw, ImageFont

W = 1024
H = 1024
BG = (248, 243, 232)
FG = (24, 22, 18)
MUTED = (96, 89, 76)
ACCENT = (148, 30, 22)
DEEP = (22, 28, 42)
GOLD = (238, 190, 60)
EMBER = (216, 92, 34)

FONTS = "/usr/share/fonts/truetype/dejavu"


def load_font(name, px):
    return ImageFont.truetype(os.path.join(FONTS, name), px)


def wrap_text(draw, text, fnt, max_w):
    """Split text into the lines that fit inside max_w pixels."""
    out, current = [], ""
    for word in text.split(" "):
        trial = (current + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            current = trial
        else:
            if current:
                out.append(current)
            current = word
    if current:
        out.append(current)
    return out


def draw_story(draw, x, y, w, tag, head, body, head_px=34):
    """Draw one story (kicker, headline, body) and return its bottom."""
    draw.text((x, y), tag, font=load_font("DejaVuSans-Bold.ttf", 19),
              fill=ACCENT)
    y += 30
    hf = load_font("DejaVuSerif-Bold.ttf", head_px)
    for line in wrap_text(draw, head, hf, w):
        draw.text((x, y), line, font=hf, fill=FG)
        y += head_px + 7
    y += 4
    bf = load_font("DejaVuSerif.ttf", 20)
    for line in wrap_text(draw, body, bf, w):
        draw.text((x, y), line, font=bf, fill=FG)
        y += 27
    return y


def draw_burst(draw, x, y, s):
    """Explosion burst above rooftops, in a box beside the lead."""
    draw.rounded_rectangle((x, y, x + s, y + s), radius=14, fill=DEEP,
                           outline=FG, width=3)
    cx, cy = x + s // 2, y + 56
    for k in range(12):
        a = math.pi * k / 6
        x1 = cx + 20 * math.cos(a)
        y1 = cy + 20 * math.sin(a)
        x2 = cx + 46 * math.cos(a)
        y2 = cy + 46 * math.sin(a)
        draw.line((x1, y1, x2, y2), fill=GOLD, width=5)
    draw.ellipse((cx - 20, cy - 20, cx + 20, cy + 20), fill=EMBER,
                 outline=GOLD, width=3)
    draw.ellipse((cx - 8, cy - 8, cx + 8, cy + 8), fill=GOLD)
    base = y + s - 12
    for bx, bw, bh in ((14, 34, 22), (56, 30, 40), (94, 36, 18),
                       (128, 22, 30)):
        draw.rectangle((x + bx, base - bh, x + bx + bw, base),
                       fill=(10, 13, 22))


LEAD = {
    "tag": "AFGHANISTAN",
    "head": "BLAST BESIDE SCHOOL KILLS SEVEN",
    "body": ("An explosion at an explosives depot beside a middle "
             "school in Kunar province killed at least seven students "
             "and injured about 100 people on Saturday, in the day's "
             "deadliest single incident."),
    "head_px": 44,
}

STORY_ROWS = [
    [
        {"tag": "GULF OF OMAN",
         "head": "U.S. DISABLES SHIP AT IRAN BLOCKADE",
         "body": ("U.S. forces disabled the Palau-flagged ship Pacific "
                  "Archer, which Washington said tried to breach its "
                  "blockade of Iran, as Tehran vowed to defy the "
                  "Hormuz closure."),
         "head_px": 34},
        {"tag": "AUSTRALIA",
         "head": "LABOR LOSES VICTORIA AFTER 12 YEARS",
         "body": ("Premier Ben Carroll conceded defeat in Victoria, "
                  "ending 12 years of Labor government. Liberal "
                  "leader Jess Wilson is set to become premier."),
         "head_px": 34},
    ],
    [
        {"tag": "TAIWAN",
         "head": "KMT HOLDS TAIPEI IN LOCAL VOTE",
         "body": ("Taiwan voted for mayors and county chiefs on "
                  "Saturday. The opposition Kuomintang held Taipei "
                  "and New Taipei, though the ruling party gained "
                  "seats elsewhere."),
         "head_px": 31},
        {"tag": "SPAIN",
         "head": "SPANIARDS VOTE IN SNAP ELECTION",
         "body": ("Spain votes on Sunday in a snap general election "
                  "called by Prime Minister Sanchez. Polls put the "
                  "conservative People's Party and Vox on course for "
                  "a majority."),
         "head_px": 31},
    ],
]

FOOT_TOP = ("ALSO TODAY  Russia says it downed 1,246 drones · "
            "Houthis, Saudis trade strikes")
FOOT_BOTTOM = ("Myanmar wedding airstrike kills about 20 · OpenAI "
               "countersues Apple · S&P 500 up 1.6%, oil near $91")


def draw_centred(draw, y, text, fnt, fill):
    w = draw.textlength(text, font=fnt)
    draw.text(((W - w) / 2, y), text, font=fnt, fill=fill)


def make_page():
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)
    m = 46
    r = W - m

    draw_centred(draw, 30, "THE WORLD IN ONE PAGE",
                 load_font("DejaVuSerif-Bold.ttf", 64), FG)
    draw.line((m, 118, r, 118), fill=FG, width=4)
    draw.line((m, 126, r, 126), fill=FG, width=1)
    draw_centred(draw, 136, "Saturday, 28 November 2026  ·  One image, "
                 "the whole day", load_font("DejaVuSans.ttf", 19), MUTED)

    draw_burst(draw, r - 168, 184, 150)
    cap = "Kunar, Afghanistan"
    cap_f = load_font("DejaVuSans.ttf", 15)
    draw.text((r - draw.textlength(cap, font=cap_f), 340), cap,
              font=cap_f, fill=MUTED)
    y = draw_story(draw, m, 178, 730, LEAD["tag"], LEAD["head"],
                   LEAD["body"], LEAD["head_px"])

    col = 448
    for row in STORY_ROWS:
        ry = y + 12
        draw.line((m, ry, r, ry), fill=FG, width=2)
        top = ry + 18
        left = draw_story(draw, m, top, col, row[0]["tag"],
                          row[0]["head"], row[0]["body"],
                          row[0]["head_px"])
        right = draw_story(draw, r - col, top, col, row[1]["tag"],
                           row[1]["head"], row[1]["body"],
                           row[1]["head_px"])
        y = max(left, right)
    assert y <= 946, "stories overflow the page"

    draw.rectangle((0, 958, W, H), fill=DEEP)
    draw.line((0, 956, W, 956), fill=ACCENT, width=2)
    draw_centred(draw, 968, FOOT_TOP,
                 load_font("DejaVuSans-Bold.ttf", 18), (240, 236, 224))
    draw_centred(draw, 998, FOOT_BOTTOM,
                 load_font("DejaVuSans.ttf", 16), (196, 200, 210))

    here = os.path.dirname(os.path.abspath(__file__))
    out = os.path.join(here, "entry.png")
    img.save(out, format="PNG", optimize=True)
    return out


if __name__ == "__main__":
    print(make_page())
