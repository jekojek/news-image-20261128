#!/usr/bin/env python3
"""Draw the front page for news-image-20261128 (Saturday 28 November 2026).

Written fresh for this edition. Renders entry.png (1024x1024) with
Python + PIL from the day's verified news (see NEWS-NOTES-2026-11-28.md
in the work folder). Deterministic: fixed strings only, no timestamps,
no randomness, no network.
"""
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (247, 243, 230)
INK = (24, 24, 24)
RED = (165, 20, 32)
GREY = (98, 98, 98)
RULE = (74, 74, 74)
WHITE = (255, 255, 255)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def load(path, size):
    return ImageFont.truetype(path, size)


def wrap_text(draw, text, fnt, max_w):
    """Greedy word wrap into lines that fit max_w pixels."""
    out, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            out.append(cur)
            cur = word
    if cur:
        out.append(cur)
    return out


def capped(draw, text, fnt, max_w, max_lines):
    """Wrap text, cutting it to max_lines with an ellipsis if needed."""
    lines = wrap_text(draw, text, fnt, max_w)
    if len(lines) <= max_lines:
        return lines
    print(f"TRUNCATED ({len(lines)}->{max_lines} lines): {text[:60]}...")
    lines = lines[:max_lines]
    while lines and draw.textlength(lines[-1] + " \u2026", font=fnt) > max_w:
        lines[-1] = lines[-1].rsplit(" ", 1)[0]
    lines[-1] = lines[-1] + " \u2026"
    return lines


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    MX = 40
    CW = W - 2 * MX

    # ---- Masthead -------------------------------------------------------
    title_f = load(SERIF_B, 56)
    title = "THE WORLD IN ONE DAY"
    tw = d.textlength(title, font=title_f)
    d.text(((W - tw) / 2, 26), title, font=title_f, fill=INK)
    d.line([(MX, 96), (MX + CW, 96)], fill=RULE, width=2)

    dateline_f = load(SANS_B, 21)
    dateline = "SATURDAY  \u2014  28 NOVEMBER 2026"
    dw = d.textlength(dateline, font=dateline_f)
    d.text(((W - dw) / 2, 108), dateline, font=dateline_f, fill=RED)
    d.line([(MX, 142), (MX + CW, 142)], fill=INK, width=3)
    d.line([(MX, 147), (MX + CW, 147)], fill=INK, width=1)

    # ---- Lead story (red box) ------------------------------------------
    lx, ly = MX, 162
    pad = 24
    inner = CW - 2 * pad
    band = 36
    head_f = load(SERIF_B, 40)
    headline = "SCHOOL BLAST IN KUNAR KILLS 10, WOUNDS 110"
    head_lines = capped(d, headline, head_f, inner, 2)
    body_f = load(SERIF, 21)
    body = (
        "An explosion at a depot holding mining explosives beside a middle "
        "school in Asadabad, in Kunar province, killed 10 people \u2014 most "
        "of them students \u2014 and wounded about 110. Officials blame "
        "carelessness at the depot; children were rushed to hospital. "
        "The exact cause is not yet established beyond that account."
    )
    body_lines = capped(d, body, body_f, inner, 6)
    lead_h = band + 14 + len(head_lines) * 50 + 10 + len(body_lines) * 28 + 18
    print(f"lead: headline {len(head_lines)} lines, body {len(body_lines)} "
          f"lines, box height {lead_h}")
    assert len(head_lines) <= 2 and len(body_lines) <= 6, "lead overflow"
    d.rectangle([lx, ly, lx + CW, ly + lead_h], outline=RED, width=3)
    d.rectangle([lx, ly, lx + CW, ly + band], fill=RED)
    kick_f = load(SANS_B, 18)
    d.text((lx + pad, ly + 8), "DISASTER  \u2014  KUNAR, AFGHANISTAN",
           font=kick_f, fill=WHITE)
    y = ly + band + 14
    for ln in head_lines:
        d.text((lx + pad, y), ln, font=head_f, fill=INK)
        y += 50
    y += 10
    for ln in body_lines:
        d.text((lx + pad, y), ln, font=body_f, fill=INK)
        y += 28

    # ---- Six stories, 2 rows x 3 columns -------------------------------
    gy = ly + lead_h + 18
    gut = 16
    col_w = (CW - 2 * gut) // 3
    grid_h = 428
    row_h = (grid_h - gut) // 2
    xs = [MX, MX + col_w + gut, MX + 2 * (col_w + gut)]
    ys = [gy, gy + row_h + gut]
    for vx in (xs[1] - gut // 2, xs[2] - gut // 2):
        d.line([(vx, gy), (vx, gy + grid_h)], fill=RULE, width=1)
    d.line([(MX, ys[1] - gut // 2), (MX + CW, ys[1] - gut // 2)],
           fill=RULE, width=1)

    stories = [
        ("GULF OF OMAN",
         "US DISABLES SHIP IN IRAN BLOCKADE",
         "US forces disabled the Palau-flagged Pacific Archer \u2014 the "
         "second vessel stopped for breaching the blockade of Iranian "
         "ports."),
        ("UKRAINE",
         "RUSSIA CLAIMS RECORD 1,246 DRONES DOWNED",
         "Moscow claims 1,246 Ukrainian drones downed overnight and nine "
         "civilians killed in Ukraine. Ukraine sank a Russian corvette "
         "off Libya."),
        ("SAUDI ARABIA",
         "HOUTHI MISSILES AT RIYADH INTERCEPTED",
         "Saudi defences shot down a cruise missile aimed at Riyadh and a "
         "ballistic missile in the south. Saudi strikes on Sanaa wounded at "
         "least 15 people."),
        ("TAIWAN",
         "KMT HOLDS TAIPEI AS DPP GAINS SEATS",
         "The Kuomintang kept Taipei and New Taipei, while the ruling DPP "
         "nearly doubled its seats. China sent 33 warplanes around "
         "Taiwan."),
        ("AUSTRALIA",
         "LABOR LOSES VICTORIA AFTER 12 YEARS",
         "The Coalition won a majority. Jess Wilson will be the first "
         "woman to win the premiership at an election; Premier Carroll "
         "lost his seat."),
        ("MYANMAR",
         "WEDDING VENUE AIRSTRIKE KILLS ABOUT 20",
         "An airstrike hit a wedding venue in a conflict area; witnesses "
         "said about 20 people died, including children. A rights group "
         "put the toll at at least 21."),
    ]
    k_f = load(SANS_B, 13)
    h_f = load(SERIF_B, 21)
    b_f = load(SERIF, 15)
    for i, (kicker, head, text) in enumerate(stories):
        cx = xs[i % 3]
        cy = ys[i // 3]
        d.text((cx, cy), kicker, font=k_f, fill=RED)
        hl = capped(d, head, h_f, col_w, 3)
        y = cy + 20
        for ln in hl:
            d.text((cx, y), ln, font=h_f, fill=INK)
            y += 26
        y += 4
        bl = capped(d, text, b_f, col_w, 4)
        for ln in bl:
            d.text((cx, y), ln, font=b_f, fill=INK)
            y += 20
        print(f"cell {i + 1}: headline {len(hl)} lines, body {len(bl)} "
              f"lines, bottom {y} (row bottom {cy + row_h})")
        assert y <= cy + row_h, f"cell {i + 1} overflow"

    # ---- Footer ----------------------------------------------------------
    fy = gy + grid_h + 16
    d.line([(MX, fy), (MX + CW, fy)], fill=RULE, width=2)
    foot_f = load(SANS, 13)
    foot = ("ALSO:  Israeli strike kills two MSF guards in Gaza  \u00b7  "
            "Kenya cult leader guilty of 123 deaths  \u00b7  Germany passes "
            "record \u20ac556bn budget  \u00b7  Spain votes Sunday in snap "
            "election")
    fl = capped(d, foot, foot_f, CW, 2)
    y = fy + 10
    for ln in fl:
        lw = d.textlength(ln, font=foot_f)
        d.text(((W - lw) / 2, y), ln, font=foot_f, fill=GREY)
        y += 18
    print(f"footer bottom {y}, canvas {H}")
    assert y <= H - 12, "footer overflow"

    img.save(OUT)
    print(f"wrote {OUT} ({os.path.getsize(OUT)} bytes)")


if __name__ == "__main__":
    build()
