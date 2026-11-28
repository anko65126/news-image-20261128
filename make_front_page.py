"""Compose the 28 November 2026 front page and store it as entry.png.

One page that carries the whole day: the blast beside a school in
Kunar, Afghanistan, as the lead, then the U.S. Navy disabling a ship
it said tried to breach the Iran blockade, Labor losing Victoria
after 12 years, Taiwan's local elections, and Spain voting on Sunday
in a snap election, with a strip of shorter items along the foot.
Drawn entirely with PIL, so the bytes never change between runs.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

SIDE = 1024
PAPER = (247, 242, 231)
INK = (26, 24, 20)
GREY = (92, 86, 74)
RED = (146, 32, 24)
NAVY = (24, 30, 44)
BURST = (214, 90, 32)
EMBER = (240, 192, 64)

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")
SERIF_B = "DejaVuSerif-Bold.ttf"
SERIF_R = "DejaVuSerif.ttf"
SANS_B = "DejaVuSans-Bold.ttf"
SANS_R = "DejaVuSans.ttf"


def font(name, size):
    return ImageFont.truetype(str(FONT_DIR / name), size)


def fit(d, text, fnt, width):
    """Greedy word wrap: the lines of text that fit inside width."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= width:
            cur = trial
        elif cur:
            lines.append(cur)
            cur = word
        else:
            cur = word
    if cur:
        lines.append(cur)
    return lines


def block(d, x, y, width, kicker, headline, body, hsize):
    """Render one story and return the y just below its last line."""
    d.text((x, y), kicker, font=font(SANS_B, 19), fill=RED)
    y += 29
    hf = font(SERIF_B, hsize)
    for ln in fit(d, headline, hf, width):
        d.text((x, y), ln, font=hf, fill=INK)
        y += hsize + 6
    y += 3
    bf = font(SERIF_R, 20)
    for ln in fit(d, body, bf, width):
        d.text((x, y), ln, font=bf, fill=INK)
        y += 27
    return y


def blast_panel(d, x, y, size):
    """A burst over a dark skyline, boxed beside the lead story."""
    d.rounded_rectangle([x, y, x + size, y + size], radius=14,
                        fill=NAVY, outline=INK, width=3)
    # Skyline silhouettes along the bottom of the panel.
    d.rectangle([x + 12, y + size - 34, x + 52, y + size - 12],
                fill=(12, 15, 24))
    d.rectangle([x + 60, y + size - 52, x + 96, y + size - 12],
                fill=(12, 15, 24))
    d.rectangle([x + 104, y + size - 28, x + 138, y + size - 12],
                fill=(12, 15, 24))
    # The burst: a jagged star above the rooftops.
    cx, cy = x + size // 2, y + 58
    import math
    outer, inner, points = 46, 18, []
    for i in range(24):
        r = outer if i % 2 == 0 else inner
        a = math.pi * i / 12 - math.pi / 2
        points.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(points, fill=BURST, outline=EMBER)
    d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=EMBER)
    # Three small embers drifting up.
    for dx, dy in ((-38, -14), (34, -20), (0, -34)):
        d.ellipse([cx + dx - 3, cy + dy - 3, cx + dx + 3, cy + dy + 3],
                  fill=EMBER)


LEAD = (
    "AFGHANISTAN",
    "BLAST BESIDE SCHOOL KILLS SEVEN",
    "An explosion at an explosives depot beside a middle school in "
    "Kunar province killed at least seven students and injured "
    "about 100 people on Saturday, in the day's deadliest single "
    "incident.",
    44,
)

ROWS = [
    [
        ("GULF OF OMAN",
         "U.S. DISABLES SHIP AT IRAN BLOCKADE",
         "U.S. forces disabled the Palau-flagged ship Pacific "
         "Archer, which Washington said tried to breach its "
         "blockade of Iran, as Tehran vowed to defy the Hormuz "
         "closure.",
         34),
        ("AUSTRALIA",
         "LABOR LOSES VICTORIA AFTER 12 YEARS",
         "Premier Ben Carroll conceded defeat in Victoria, ending "
         "12 years of Labor government. Liberal leader Jess Wilson "
         "is set to become premier.",
         34),
    ],
    [
        ("TAIWAN",
         "KMT HOLDS TAIPEI IN LOCAL VOTE",
         "Taiwan voted for mayors and county chiefs on Saturday. "
         "The opposition Kuomintang held Taipei and New Taipei, "
         "though the ruling party gained seats elsewhere.",
         31),
        ("SPAIN",
         "SPANIARDS VOTE IN SNAP ELECTION",
         "Spain votes on Sunday in a snap general election called "
         "by Prime Minister Sanchez. Polls put the conservative "
         "People's Party and Vox on course for a majority.",
         31),
    ],
]

BAND_TOP = ("ALSO TODAY  Russia says it downed 1,246 drones · "
            "Houthis, Saudis trade strikes")
BAND_BOTTOM = ("Myanmar wedding airstrike kills about 20 · OpenAI "
               "countersues Apple · S&P 500 up 1.6%, oil near $91")


def centred(d, y, text, fnt, fill):
    d.text(((SIDE - d.textlength(text, font=fnt)) / 2, y), text,
           font=fnt, fill=fill)


def build_page():
    page = Image.new("RGB", (SIDE, SIDE), PAPER)
    d = ImageDraw.Draw(page)
    margin = 46
    right = SIDE - margin

    centred(d, 30, "THE WORLD IN ONE PAGE", font(SERIF_B, 64), INK)
    d.line([margin, 118, right, 118], fill=INK, width=4)
    d.line([margin, 126, right, 126], fill=INK, width=1)
    centred(d, 136, "Saturday, 28 November 2026  ·  One image, the "
            "whole day", font(SANS_R, 19), GREY)

    blast_panel(d, right - 168, 184, 150)
    y = block(d, margin, 178, 730, *LEAD)

    col_w = 448
    for row in ROWS:
        rule_y = y + 12
        d.line([margin, rule_y, right, rule_y], fill=INK, width=2)
        row_y = rule_y + 18
        ends = [block(d, margin, row_y, col_w, *row[0]),
                block(d, right - col_w, row_y, col_w, *row[1])]
        y = max(ends)
    assert y <= 946, "stories overflow the page"

    d.rectangle([0, 958, SIDE, SIDE], fill=NAVY)
    centred(d, 968, BAND_TOP, font(SANS_B, 18), (240, 236, 224))
    centred(d, 998, BAND_BOTTOM, font(SANS_R, 16), (196, 200, 210))

    out = Path(__file__).with_name("entry.png")
    page.save(out, format="PNG", optimize=True)
    return out


if __name__ == "__main__":
    print(build_page())
