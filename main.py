"""Sunday Front Page - 6 December 2026.

Writes one deterministic newspaper-style PNG to /output/entry.png.
All news facts are embedded below; the program uses no network.
Every story names its source and the date 6 December 2026 on the page.
"""
import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

W = 1024
H = 1024
OUT = "/output/entry.png"

PAPER = (247, 242, 231)
INK = (24, 24, 24)
MUTED = (92, 86, 76)
RED = (178, 34, 34)
NAVY = (27, 58, 88)
TEAL = (18, 110, 110)
GOLD = (176, 124, 22)
CARD = (255, 252, 245)
RULE = (24, 24, 24)

FONT_CANDIDATES = {
    "serif_bold": [
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
        "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf",
    ],
    "serif": [
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf",
        "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf",
    ],
    "sans_bold": [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
        "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf",
    ],
    "sans": [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
        "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf",
    ],
}


def font(kind, size):
    for path in FONT_CANDIDATES[kind]:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                pass
    try:
        return ImageFont.load_default(size=size)
    except TypeError:
        return ImageFont.load_default()


def wrap(draw, text, fnt, max_width):
    words = text.split()
    lines = []
    cur = ""
    for word in words:
        trial = word if not cur else cur + " " + word
        box = draw.textbbox((0, 0), trial, font=fnt)
        if box[2] - box[0] <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_text_block(draw, x, y, text, fnt, max_width, fill, leading):
    lines = wrap(draw, text, fnt, max_width)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def draw_plane_scene(draw, x, y, w, h):
    # Ocean panel with search grid, a ship and a plane silhouette.
    draw.rectangle([x, y, x + w, y + h], fill=(203, 226, 235), outline=INK, width=2)
    for gx in range(x + 24, x + w - 8, 36):
        draw.line([gx, y + 8, gx, y + h - 8], fill=(150, 188, 204), width=1)
    for gy in range(y + 24, y + h - 8, 30):
        draw.line([x + 8, gy, x + w - 8, gy], fill=(150, 188, 204), width=1)
    # sea waves
    for i in range(5):
        wy = y + h - 34 - i * 12
        draw.arc([x + 14, wy, x + 64, wy + 16], 180, 360, fill=NAVY, width=2)
        draw.arc([x + 70, wy, x + 120, wy + 16], 180, 360, fill=NAVY, width=2)
    # ship
    sx, sy = x + w - 118, y + h - 52
    draw.polygon([(sx, sy), (sx + 84, sy), (sx + 70, sy + 18), (sx + 12, sy + 18)], fill=INK)
    draw.rectangle([sx + 26, sy - 18, sx + 58, sy], fill=RED)
    draw.line([sx + 42, sy - 18, sx + 42, sy - 34], fill=INK, width=3)
    # plane silhouette
    px, py = x + 34, y + 30
    draw.polygon([(px, py + 16), (px + 92, py + 4), (px + 104, py + 12), (px + 96, py + 24),
                  (px + 44, py + 30), (px + 30, py + 44), (px + 18, py + 44), (px + 26, py + 28),
                  (px + 8, py + 30)], fill=INK)
    draw.polygon([(px + 52, py + 10), (px + 70, py - 8), (px + 80, py - 6), (px + 68, py + 12)], fill=INK)
    draw.ellipse([px + 76, py + 10, px + 86, py + 18], fill=PAPER)
    draw.text((x + 10, y + h - 22), "Search area: southern Indian Ocean", font=font("sans", 13), fill=NAVY)


def draw_icon(draw, kind, x, y, s):
    # Small deterministic scene marks, one per card.
    if kind == "scales":
        draw.line([x + s // 2, y, x + s // 2, y + s - 6], fill=INK, width=3)
        draw.line([x + 4, y + 8, x + s - 4, y + 8], fill=INK, width=3)
        draw.polygon([(x + 2, y + 24), (x + 22, y + 24), (x + 12, y + 12)], outline=INK, width=2)
        draw.polygon([(x + s - 22, y + 24), (x + s - 2, y + 24), (x + s - 12, y + 12)], outline=INK, width=2)
        draw.rectangle([x + 8, y + s - 8, x + s - 8, y + s - 3], fill=INK)
    elif kind == "boat":
        draw.polygon([(x + 4, y + s - 14), (x + s - 4, y + s - 14), (x + s - 12, y + s - 4), (x + 12, y + s - 4)], fill=NAVY)
        draw.rectangle([x + s // 2 - 8, y + 6, x + s // 2 + 8, y + s - 14], fill=RED)
        draw.arc([x + 2, y + s - 8, x + 22, y + s + 2], 180, 360, fill=TEAL, width=2)
        draw.arc([x + s - 22, y + s - 8, x + s - 2, y + s + 2], 180, 360, fill=TEAL, width=2)
    elif kind == "yen":
        draw.ellipse([x + 3, y + 3, x + s - 3, y + s - 3], fill=(245, 205, 92), outline=GOLD, width=3)
        draw.text((x + s // 2 - 8, y + 5), "¥", font=font("sans_bold", 26), fill=INK)
    elif kind == "phone":
        draw.rounded_rectangle([x + 8, y + 2, x + s - 8, y + s - 2], radius=6, fill=INK)
        draw.rectangle([x + 12, y + 8, x + s - 12, y + s - 12], fill=(203, 226, 235))
        draw.line([x + 15, y + 16, x + s - 15, y + 16], fill=RED, width=3)
        draw.line([x + 15, y + 24, x + s - 20, y + 24], fill=MUTED, width=2)
    elif kind == "pin":
        draw.ellipse([x + 8, y + 2, x + s - 8, y + s - 14], fill=RED, outline=INK, width=2)
        draw.polygon([(x + s // 2 - 7, y + s - 16), (x + s // 2 + 7, y + s - 16), (x + s // 2, y + s - 2)], fill=RED)
        draw.ellipse([x + s // 2 - 5, y + 10, x + s // 2 + 5, y + 20], fill=PAPER)
    elif kind == "candle":
        draw.rectangle([x + s // 2 - 7, y + 16, x + s // 2 + 7, y + s - 4], fill=PAPER, outline=INK, width=2)
        draw.ellipse([x + s // 2 - 5, y + 2, x + s // 2 + 5, y + 16], fill=(245, 160, 40), outline=GOLD, width=1)
        draw.line([x + 4, y + s - 3, x + s - 4, y + s - 3], fill=INK, width=2)
    else:
        draw.ellipse([x + 4, y + 4, x + s - 4, y + s - 4], outline=INK, width=2)


LEAD = {
    "kicker": "LEAD STORY  •  ASIA-PACIFIC",
    "headline": "MH370 Search Resumes After 12 Years",
    "body": ("The search for Malaysia Airlines flight MH370, missing for over "
             "12 years, was resuming on Sunday, families said, renewing hope "
             "for answers. Malaysia Airlines confirmed the restart by email "
             "on 4 December, and families will be told of any findings."),
    "source": "Reuters  •  6 December 2026",
}

CARDS = [
    {
        "kicker": "UNITED STATES",
        "headline": "First U.S. Military Execution Since 1961",
        "body": ("The Army executed former major Nidal Hasan by firing squad "
                 "at Fort Hood on Saturday, Reuters witnessed, for the 2009 "
                 "Fort Hood shooting. He was pronounced dead at 1:17 p.m."),
        "source": "Reuters  •  6 December 2026",
        "icon": "scales",
        "accent": RED,
    },
    {
        "kicker": "EAST ASIA",
        "headline": "China Expels Japanese Boat Near Disputed Isles",
        "body": ("China's coast guard said Sunday it drove away a Japanese "
                 "fishing boat near the Senkaku/Diaoyu isles. Kyodo said it "
                 "was the 22nd such entry into Japan's waters this year."),
        "source": "Reuters / Xinhua  •  6 December 2026",
        "icon": "boat",
        "accent": NAVY,
    },
    {
        "kicker": "MONEY  •  JAPAN",
        "headline": "Bank of Japan to Raise Rate to 1.5%",
        "body": ("The Bank of Japan told the government it plans to raise its "
                 "policy rate to 1.5% from 1.25% next week, Kyodo reported "
                 "Sunday, ahead of its 17–18 December meeting."),
        "source": "Reuters / Kyodo  •  6 December 2026",
        "icon": "yen",
        "accent": GOLD,
    },
    {
        "kicker": "TECHNOLOGY  •  AUSTRALIA",
        "headline": "Teen Social Ban Hits 1.5 Million Accounts",
        "body": ("Meta said Sunday it removed 1,536,000 Australian teen "
                 "accounts on Facebook and Instagram in the first year of "
                 "the under-16 social media ban."),
        "source": "Reuters  •  6 December 2026",
        "icon": "phone",
        "accent": TEAL,
    },
    {
        "kicker": "AFRICA  •  SOMALIA",
        "headline": "Heavy Fighting Erupts in Baidoa",
        "body": ("Heavy fighting broke out in Somalia's southern city of "
                 "Baidoa on Sunday, local media and the state news agency "
                 "said, with conflicting accounts of who held parts of the city."),
        "source": "Reuters  •  6 December 2026",
        "icon": "pin",
        "accent": RED,
    },
    {
        "kicker": "INDONESIA  •  PAPUA & KENDARI",
        "headline": "Unrest Toll Reaches 64; 11,111 Displaced",
        "body": ("Police recorded 64 deaths in unrest in Kendari and Papua — "
                 "62 in Papua and two in Kendari — with 11,111 people "
                 "displaced, Polri said; two hoax suspects were named."),
        "source": "Polri via BBC Indonesia  •  6 Dec 2026",
        "icon": "candle",
        "accent": NAVY,
    },
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    margin = 36

    # Masthead
    d.text((margin, 22), "THE SUNDAY FRONT PAGE", font=font("serif_bold", 44), fill=INK)
    d.text((margin, 74), "Sunday, 6 December 2026 (UTC)  •  World news in one image  •  One page, one day",
           font=font("sans_bold", 17), fill=MUTED)
    d.line([margin, 104, W - margin, 104], fill=INK, width=4)
    d.line([margin, 112, W - margin, 112], fill=RED, width=2)

    # Lead story
    lead_y = 126
    d.text((margin, lead_y), LEAD["kicker"], font=font("sans_bold", 15), fill=RED)
    y = draw_text_block(d, margin, lead_y + 22, LEAD["headline"], font("serif_bold", 36),
                        560, INK, 42)
    y = draw_text_block(d, margin, y + 4, LEAD["body"], font("serif", 18), 560, INK, 24)
    d.text((margin, y + 2), LEAD["source"], font=font("sans_bold", 15), fill=NAVY)
    draw_plane_scene(d, 628, lead_y + 6, 360, 218)
    d.text((628, lead_y + 230), "MH370 vanished in 2014 with 239 people aboard.",
           font=font("sans", 14), fill=MUTED)

    grid_top = 414
    d.line([margin, grid_top - 12, W - margin, grid_top - 12], fill=INK, width=2)

    # Six cards: 2 columns x 3 rows
    col_w = (W - margin * 2 - 16) // 2
    row_h = 168
    for i, card in enumerate(CARDS):
        col = i % 2
        row = i // 2
        x = margin + col * (col_w + 16)
        y0 = grid_top + row * (row_h + 10)
        d.rectangle([x, y0, x + col_w, y0 + row_h], fill=CARD, outline=INK, width=2)
        d.rectangle([x, y0, x + col_w, y0 + 8], fill=card["accent"])
        draw_icon(d, card["icon"], x + col_w - 52, y0 + 16, 40)
        d.text((x + 14, y0 + 14), card["kicker"], font=font("sans_bold", 13), fill=card["accent"])
        yy = draw_text_block(d, x + 14, y0 + 34, card["headline"], font("serif_bold", 21),
                             col_w - 76, INK, 25)
        yy = draw_text_block(d, x + 14, yy + 2, card["body"], font("serif", 14),
                             col_w - 28, INK, 18)
        d.text((x + 14, y0 + row_h - 24), card["source"], font=font("sans_bold", 13), fill=NAVY)

    footer_y = grid_top + 3 * (row_h + 10) + 6
    d.line([margin, footer_y, W - margin, footer_y], fill=INK, width=2)
    d.text((margin, footer_y + 8),
           "Every story above is dated Sunday 6 December 2026 (UTC) and names its source.  •  Facts embedded in the program; no network used.",
           font=font("sans", 13), fill=MUTED)
    d.text((margin, footer_y + 28),
           "Also Sunday: Bondi Beach commemoration in Sydney (Reuters, 6 Dec 2026)  •  NZ acting PM Luxon to act as finance minister (Reuters, 6 Dec 2026).",
           font=font("sans", 13), fill=MUTED)

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    img.save(OUT, format="PNG", optimize=True)


if __name__ == "__main__":
    main()
