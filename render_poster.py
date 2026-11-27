#!/usr/bin/env python3
"""Render the 26 November 2026 world-news poster as a 1024x1024 PNG.

Reads stories.json next to this file (first story is the lead, the other
six fill a 2x3 grid) and writes the PNG to the path in argv[1].
No network, no timestamps, no randomness: two runs give identical bytes.
"""

import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

# --- canvas -----------------------------------------------------------------
W, H = 1024, 1024
MARGIN = 36

# --- palette ----------------------------------------------------------------
NAVY = (13, 27, 42)        # page background
PANEL = (22, 40, 60)       # story card fill
PANEL_EDGE = (46, 66, 88)  # story card border
WHITE = (245, 244, 238)
MUTED = (183, 196, 208)    # summary grey-blue
FAINT = (143, 160, 179)    # footer grey-blue
GOLD = (233, 180, 76)      # date line, rules
RED = (214, 69, 65)

TAG_COLORS = {
    "STORM": (214, 69, 65),
    "LONDON": (74, 144, 217),
    "TAIWAN": (42, 157, 143),
    "MARKETS": (106, 153, 78),
    "SPACE": (123, 94, 167),
    "SEOUL": (224, 123, 57),
    "ECB": (201, 162, 39),
}

# --- fonts ------------------------------------------------------------------
SERIF_BOLD = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
    "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf",
]
SANS = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf",
]
SANS_BOLD = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf",
]


def load_font(paths, size):
    for p in paths:
        try:
            return ImageFont.truetype(p, size)
        except OSError:
            continue
    return ImageFont.load_default()


def wrap(draw, text, font, width):
    """Greedy word wrap; returns a list of lines that fit `width`."""
    lines, current = [], ""
    for word in text.split():
        trial = (current + " " + word).strip()
        if draw.textlength(trial, font=font) <= width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def fit_text(draw, text, paths, size, width, max_lines, floor=14):
    """Wrap text, shrinking the font until it fits in max_lines."""
    size_now = size
    while size_now >= floor:
        font = load_font(paths, size_now)
        lines = wrap(draw, text, font, width)
        if len(lines) <= max_lines:
            return font, lines
        size_now -= 2
    font = load_font(paths, floor)
    return font, wrap(draw, text, font, width)[:max_lines]


def text_height(draw, text, font):
    box = draw.textbbox((0, 0), text, font=font)
    return box[3] - box[1]


# --- small drawn icons ------------------------------------------------------
def draw_icon(draw, kind, cx, cy, size, color):
    """Draw a tiny pictogram centred on (cx, cy) inside a `size` box."""
    s = size / 2.0
    if kind == "bolt":
        pts = [
            (cx + 0.18 * s, cy - s),
            (cx - 0.62 * s, cy + 0.12 * s),
            (cx - 0.08 * s, cy + 0.12 * s),
            (cx - 0.18 * s, cy + s),
            (cx + 0.62 * s, cy - 0.12 * s),
            (cx + 0.08 * s, cy - 0.12 * s),
        ]
        draw.polygon(pts, fill=color)
    elif kind == "flag":
        draw.line([(cx - 0.55 * s, cy - s), (cx - 0.55 * s, cy + s)],
                  fill=color, width=4)
        draw.polygon([
            (cx - 0.55 * s, cy - s),
            (cx + 0.7 * s, cy - 0.55 * s),
            (cx - 0.55 * s, cy - 0.1 * s),
        ], fill=color)
    elif kind == "bars":
        base = cy + 0.7 * s
        widths = 0.34 * s
        for i, h in enumerate((0.5, 0.95, 1.4)):
            x0 = cx - 0.8 * s + i * 0.62 * s
            draw.rectangle([x0, base - h * s, x0 + widths, base], fill=color)
    elif kind == "rocket":
        draw.polygon([
            (cx, cy - s),
            (cx + 0.34 * s, cy - 0.25 * s),
            (cx + 0.34 * s, cy + 0.35 * s),
            (cx - 0.34 * s, cy + 0.35 * s),
            (cx - 0.34 * s, cy - 0.25 * s),
        ], fill=color)
        draw.polygon([
            (cx - 0.5 * s, cy + 0.35 * s),
            (cx - 0.34 * s, cy + 0.1 * s),
            (cx - 0.34 * s, cy + 0.55 * s),
        ], fill=color)
        draw.polygon([
            (cx + 0.5 * s, cy + 0.35 * s),
            (cx + 0.34 * s, cy + 0.1 * s),
            (cx + 0.34 * s, cy + 0.55 * s),
        ], fill=color)
        draw.polygon([
            (cx, cy + s),
            (cx - 0.2 * s, cy + 0.45 * s),
            (cx + 0.2 * s, cy + 0.45 * s),
        ], fill=GOLD)
    else:  # globe
        draw.ellipse([cx - s, cy - s, cx + s, cy + s], outline=color, width=4)
        draw.ellipse([cx - 0.45 * s, cy - s, cx + 0.45 * s, cy + s],
                     outline=color, width=3)
        draw.line([(cx - s, cy), (cx + s, cy)], fill=color, width=3)
        draw.arc([cx - s, cy - 0.45 * s, cx + s, cy + 0.45 * s],
                 200, 340, fill=color, width=3)


def draw_chip(draw, x, y, label, color):
    """Small rounded tag chip; returns its width."""
    font = load_font(SANS_BOLD, 20)
    w = int(draw.textlength(label, font=font)) + 26
    h = 34
    draw.rounded_rectangle([x, y, x + w, y + h], radius=8, fill=color)
    draw.text((x + 13, y + 5), label, font=font, fill=WHITE)
    return w


# --- sections ---------------------------------------------------------------
def draw_header(draw):
    mast = load_font(SERIF_BOLD, 66)
    title = "THE WORLD TODAY"
    tw = draw.textlength(title, font=mast)
    draw.text(((W - tw) / 2, 24), title, font=mast, fill=WHITE)
    date_font = load_font(SANS_BOLD, 28)
    date = "THURSDAY  ·  26 NOVEMBER 2026"
    dw = draw.textlength(date, font=date_font)
    draw.text(((W - dw) / 2, 106), date, font=date_font, fill=GOLD)
    draw.line([(MARGIN, 152), (W - MARGIN, 152)], fill=GOLD, width=3)


def draw_lead(draw, story):
    x0, y0, x1, y1 = MARGIN, 170, W - MARGIN, 380
    draw.rectangle([x0, y0, x1, y1], fill=PANEL, outline=PANEL_EDGE, width=2)
    draw.rectangle([x0, y0, x0 + 12, y1], fill=TAG_COLORS["STORM"])
    chip_x, chip_y = x0 + 34, y0 + 18
    draw_chip(draw, chip_x, chip_y, story["tag"], TAG_COLORS["STORM"])

    text_w = 690
    font, lines = fit_text(draw, story["headline"], SANS_BOLD, 38,
                           text_w, 2)
    ty = chip_y + 48
    for line in lines:
        draw.text((chip_x, ty), line, font=font, fill=WHITE)
        ty += text_height(draw, line, font) + 4

    sfont, slines = fit_text(draw, story["summary"], SANS, 21, text_w, 2)
    ty += 6
    for line in slines:
        draw.text((chip_x, ty), line, font=sfont, fill=MUTED)
        ty += text_height(draw, line, sfont) + 4

    # big bolt in a ring on the right
    cx, cy = 878, 275
    draw.ellipse([cx - 64, cy - 64, cx + 64, cy + 64],
                 outline=GOLD, width=4)
    draw_icon(draw, "bolt", cx, cy, 84, GOLD)


def draw_card(draw, story, x0, y0, w, h):
    draw.rectangle([x0, y0, x0 + w, y0 + h], fill=PANEL,
                   outline=PANEL_EDGE, width=2)
    color = TAG_COLORS.get(story["tag"], GOLD)
    top = 8
    draw.rectangle([x0, y0, x0 + w, y0 + top], fill=color)
    pad = 18
    draw_chip(draw, x0 + pad, y0 + top + 10, story["tag"], color)
    draw_icon(draw, story["icon"], x0 + w - pad - 20, y0 + top + 28,
              34, color)

    text_w = w - 2 * pad
    font, lines = fit_text(draw, story["headline"], SANS_BOLD, 23,
                           text_w, 2)
    ty = y0 + top + 50
    for line in lines:
        draw.text((x0 + pad, ty), line, font=font, fill=WHITE)
        ty += text_height(draw, line, font) + 3

    sfont, slines = fit_text(draw, story["summary"], SANS, 17, text_w, 2)
    ty += 4
    for line in slines:
        draw.text((x0 + pad, ty), line, font=sfont, fill=MUTED)
        ty += text_height(draw, line, sfont) + 3


def draw_grid(draw, stories):
    cols, rows = 2, 3
    gap_x, gap_y = 20, 14
    top, bottom = 396, 946
    cw = (W - 2 * MARGIN - (cols - 1) * gap_x) // cols
    ch = (bottom - top - (rows - 1) * gap_y) // rows
    for i, story in enumerate(stories[:6]):
        r, c = divmod(i, cols)
        x = MARGIN + c * (cw + gap_x)
        y = top + r * (ch + gap_y)
        draw_card(draw, story, x, y, cw, ch)


def draw_footer(draw):
    font = load_font(SANS, 18)
    line = "Sources: Reuters  ·  The Times  ·  WSJ  ·  NASA  ·  Executive Yuan  —  26 November 2026"
    lw = draw.textlength(line, font=font)
    draw.text(((W - lw) / 2, 960), line, font=font, fill=FAINT)


def main():
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("entry.png")
    here = Path(__file__).resolve().parent
    stories = json.loads((here / "stories.json").read_text(encoding="utf-8"))

    img = Image.new("RGB", (W, H), NAVY)
    draw = ImageDraw.Draw(img)
    draw_header(draw)
    draw_lead(draw, stories[0])
    draw_grid(draw, stories[1:])
    draw_footer(draw)

    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out, format="PNG")


if __name__ == "__main__":
    main()
