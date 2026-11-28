#!/usr/bin/env python3
"""Draw the front page for 28 November 2026 as one 1024x1024 PNG.

Newspaper layout, drawn fresh with PIL: masthead, dateline, a red lead
box for the Kunar school blast, a 2x3 grid of world-news cells and an
ALSO footer. Every string comes from the verified research notes; the
script refuses to truncate any text (it raises instead), so a render
that finishes has no cut-off cells.
"""

import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (246, 241, 226)
INK = (24, 24, 22)
RED = (164, 30, 34)
GREY = (90, 86, 78)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
LIB_DIR = "/usr/share/fonts/truetype/liberation"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


def lfont(name, size):
    """Liberation fonts: Times-metric, narrower than DejaVu — fits the
    newspaper columns the way a real front page does."""
    return ImageFont.truetype(os.path.join(LIB_DIR, name), size)


SERIF = "DejaVuSerif.ttf"
SERIF_BOLD = "DejaVuSerif-Bold.ttf"
SANS = "DejaVuSans.ttf"
SANS_BOLD = "DejaVuSans-Bold.ttf"


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap. Returns a list of lines; never breaks a word."""
    lines = []
    for paragraph in text.split("\n"):
        words = paragraph.split()
        cur = ""
        for word in words:
            trial = word if not cur else cur + " " + word
            if draw.textlength(trial, font=fnt) <= max_w:
                cur = trial
            else:
                if not cur:
                    raise ValueError(f"single word too wide: {word!r}")
                lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
    return lines


def draw_lines(draw, lines, fnt, x, y, color, line_h, max_lines):
    """Draw lines top-left anchored; raise if they do not fit."""
    if len(lines) > max_lines:
        raise ValueError(
            f"text needs {len(lines)} lines, only {max_lines} allowed: "
            + lines[max_lines]
        )
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=color)
        y += line_h
    return y


def centered(draw, text, fnt, cx, y, color):
    w = draw.textlength(text, font=fnt)
    draw.text((cx - w / 2, y), text, font=fnt, fill=color)
    return y


LEAD_BODY = (
    "An explosion at a depot holding mining explosives beside a middle "
    "school in Asadabad, in Kunar province, killed 10 people — most of "
    "them students — and wounded about 110. Officials blame carelessness "
    "at the depot; children were rushed to hospital. The exact cause is "
    "not yet established beyond that account."
)

CELLS = [
    (
        "GULF OF OMAN",
        "US DISABLES SHIP IN IRAN BLOCKADE",
        "US forces disabled the Palau-flagged Pacific Archer — the "
        "second vessel stopped for breaching the blockade of Iranian ports.",
    ),
    (
        "UKRAINE",
        "RUSSIA CLAIMS 1,246 DRONES DOWNED",
        "Moscow claims 1,246 Ukrainian drones downed overnight and nine "
        "civilians killed in Ukraine. Ukraine sank a Russian corvette "
        "off Libya.",
    ),
    (
        "SAUDI ARABIA",
        "HOUTHI MISSILES AT RIYADH INTERCEPTED",
        "Saudi defences shot down a cruise missile aimed at Riyadh and "
        "a ballistic missile in the south. Saudi strikes on Sanaa "
        "wounded at least 15 people.",
    ),
    (
        "TAIWAN",
        "KMT HOLDS TAIPEI AS DPP GAINS SEATS",
        "The Kuomintang kept Taipei and New Taipei, while the ruling DPP "
        "nearly doubled its seats. China sent 33 warplanes around Taiwan.",
    ),
    (
        "AUSTRALIA",
        "LABOR LOSES VICTORIA AFTER 12 YEARS",
        "The Coalition won a majority. Jess Wilson will be the first "
        "woman to win the premiership at an election; Premier Carroll "
        "lost his seat.",
    ),
    (
        "MYANMAR",
        "WEDDING AIRSTRIKE KILLS ABOUT 20",
        "An airstrike hit a wedding venue; witnesses said about 20 people "
        "died, including children. The toll was put at at least 21.",
    ),
]

FOOTER = (
    "ALSO: Israeli strike kills two MSF guards in Gaza · Kenya cult "
    "leader guilty of 123 deaths · Germany passes record €556bn budget · "
    "Spain votes Sunday in snap election"
)


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # --- masthead -------------------------------------------------------
    masthead = font(SERIF_BOLD, 62)
    centered(d, "THE WORLD IN ONE DAY", masthead, W // 2, 26, INK)
    d.line([(40, 102), (984, 102)], fill=INK, width=2)

    # --- dateline -------------------------------------------------------
    date_font = font(SANS_BOLD, 26)
    centered(d, "SATURDAY — 28 NOVEMBER 2026", date_font, W // 2, 114, RED)
    d.line([(40, 150), (984, 150)], fill=INK, width=3)
    d.line([(40, 156), (984, 156)], fill=INK, width=1)

    # --- lead box -------------------------------------------------------
    box = (40, 172, 984, 468)
    d.rectangle(box, outline=RED, width=3)
    d.rectangle([box[0] + 3, box[1] + 3, box[2] - 3, box[1] + 37], fill=RED)
    kick = font(SANS_BOLD, 20)
    d.text((box[0] + 16, box[1] + 9), "DISASTER — KUNAR, AFGHANISTAN",
           font=kick, fill=(255, 255, 255))

    head_font = font(SERIF_BOLD, 48)
    head_lines = wrap(d, "SCHOOL BLAST IN KUNAR KILLS 10, WOUNDS 110",
                      head_font, 912)
    y = draw_lines(d, head_lines, head_font, 56, 222, INK, 56, 2)

    body_font = font(SERIF, 22)
    body_lines = wrap(d, LEAD_BODY, body_font, 912)
    draw_lines(d, body_lines, body_font, 56, y + 10, INK, 29, 5)

    # --- story grid -----------------------------------------------------
    cols = [(40, 344), (356, 660), (672, 984)]
    rows = [(488, 692), (700, 904)]
    for cx in (350, 666):
        d.line([(cx, 488), (cx, 904)], fill=INK, width=1)
    d.line([(40, 696), (984, 696)], fill=INK, width=1)

    kick_font = font(SANS_BOLD, 17)
    cell_head = lfont("LiberationSerif-Bold.ttf", 27)
    cell_body = lfont("LiberationSerif-Regular.ttf", 18)

    for i, (kicker, headline, body) in enumerate(CELLS):
        x0, x1 = cols[i % 3]
        y0, y1 = rows[i // 3]
        cell_w = x1 - x0
        d.text((x0, y0), kicker, font=kick_font, fill=RED)
        h_lines = wrap(d, headline, cell_head, cell_w)
        y = draw_lines(d, h_lines, cell_head, x0, y0 + 24, INK, 28, 3)
        b_lines = wrap(d, body, cell_body, cell_w)
        end_y = draw_lines(d, b_lines, cell_body, x0, y + 6, INK, 22, 5)
        if end_y > y1 - 2:
            raise ValueError(f"cell {kicker} overflows its row: ends {end_y}")

    # --- footer ---------------------------------------------------------
    d.line([(40, 920), (984, 920)], fill=INK, width=2)
    foot_font = font(SANS, 17)
    f_lines = wrap(d, FOOTER, foot_font, 944)
    y = 934
    for line in f_lines:
        centered(d, line, foot_font, W // 2, y, GREY)
        y += 22

    img.save(OUT, "PNG")
    size = os.path.getsize(OUT)
    print(f"wrote {OUT}: {W}x{H}, {size} bytes")
    if size > 1024 * 1024:
        raise SystemExit("entry.png exceeds 1 MiB")
    return OUT


if __name__ == "__main__":
    build()
