#!/usr/bin/env python3
"""Generate Phase 2 English graphics for Card Hero:
  - All 24 Chapter Title Cards (BG/Chapter_1.z .. Chapter_10.z, Chapter_11_1.z .. Chapter_11_14.z)
    at native 256x80 RGBA (<= 15 colors, 4bpp-ready, matching the original yellow/blue/orange hex banner).
"""
from __future__ import annotations

import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "assets" / "en" / "chapters"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# Pick a crisp bold Windows font
FONT_CANDIDATES = [
    r"C:\Windows\Fonts\arialbd.ttf",
    r"C:\Windows\Fonts\segoeuib.ttf",
    r"C:\Windows\Fonts\calibrib.ttf",
]
FONT_PATH = next((p for p in FONT_CANDIDATES if os.path.exists(p)), None)

# (rom_stem, top_badge, main_title, arc_label, arc_color)
CHAPTERS: list[tuple[str, str, str, str, tuple[int, int, int]]] = [
    # Speed Battle Arc (orange)
    ("Chapter_1",  "Chapter 1",  "What's Card Hero?",      "Speed Battle Arc", (255, 136, 16)),
    ("Chapter_2",  "Chapter 2",  "Fateful Encounter",      "Speed Battle Arc", (255, 136, 16)),
    ("Chapter_3",  "Chapter 3",  "The Card Hero Club",     "Speed Battle Arc", (255, 136, 16)),
    ("Chapter_4",  "Chapter 4",  "Super Cards Arrive!",    "Speed Battle Arc", (255, 136, 16)),
    ("Chapter_5",  "Chapter 5",  "The Kurama Club",        "Speed Battle Arc", (255, 136, 16)),
    # Junior Rule Arc (emerald green)
    ("Chapter_6",  "Chapter 6",  "A Brand-New Rule",       "Junior Rule Arc",  (32, 184, 72)),
    ("Chapter_7",  "Chapter 7",  "Inter-School Tourney",   "Junior Rule Arc",  (32, 184, 72)),
    ("Chapter_8",  "Chapter 8",  "The National Tourney",   "Junior Rule Arc",  (32, 184, 72)),
    # Senior Rule Arc (cyan-blue)
    ("Chapter_9",  "Chapter 9",  "The Magical Master",     "Senior Rule Arc",  (24, 152, 240)),
    # Pro Rule Arc (crimson)
    ("Chapter_10", "Chapter 10", "The Phantom Master",     "Pro Rule Arc",     (224, 48, 64)),
    # Tournaments (14 cups)
    ("Chapter_11_1",  "Tournament", "Speed Open Tourney",   "Speed Battle",     (255, 136, 16)),
    ("Chapter_11_2",  "Tournament", "Junior Open Tourney",  "Junior Rule",      (32, 184, 72)),
    ("Chapter_11_3",  "Tournament", "Senior White Tourney", "Senior Rule",      (24, 152, 240)),
    ("Chapter_11_4",  "Tournament", "Pro Black Tourney",    "Pro Rule",         (224, 48, 64)),
    ("Chapter_11_5",  "Tournament", "Speed Student Cup",    "Speed Battle",     (255, 136, 16)),
    ("Chapter_11_6",  "Tournament", "Ancient Battler Jr.",  "Junior Rule",      (32, 184, 72)),
    ("Chapter_11_7",  "Tournament", "Senior Black Tourney", "Senior Rule",      (24, 152, 240)),
    ("Chapter_11_8",  "Tournament", "Pro White Tourney",    "Pro Rule",         (224, 48, 64)),
    ("Chapter_11_9",  "Tournament", "Junior Gamble Cup",    "Junior Rule",      (32, 184, 72)),
    ("Chapter_11_10", "Tournament", "Senior Advanced Cup",  "Senior Rule",      (24, 152, 240)),
    ("Chapter_11_11", "Tournament", "Pro Advanced Cup",     "Pro Rule",         (224, 48, 64)),
    ("Chapter_11_12", "Tournament", "Speed Advanced Cup",   "Speed Battle",     (255, 136, 16)),
    ("Chapter_11_13", "Tournament", "Ancient Battler Sr.",  "Senior Rule",      (24, 152, 240)),
    ("Chapter_11_14", "Tournament", "Ancient Battler Pro",  "Pro Rule",         (224, 48, 64)),
]


def draw_hex_bar(draw: ImageDraw.ImageDraw, x0: int, y0: int, x1: int, y1: int, bevel: int, fill, border, bw: int = 3):
    ym = (y0 + y1) // 2
    outer = [(x0 + bevel, y0), (x1 - bevel, y0), (x1, ym), (x1 - bevel, y1), (x0 + bevel, y1), (x0, ym)]
    draw.polygon(outer, fill=border)
    inner = [
        (x0 + bevel + bw - 1, y0 + bw),
        (x1 - bevel - bw + 1, y0 + bw),
        (x1 - bw - 1, ym),
        (x1 - bevel - bw + 1, y1 - bw),
        (x0 + bevel + bw - 1, y1 - bw),
        (x0 + bw + 1, ym),
    ]
    draw.polygon(inner, fill=fill)


def draw_outlined_text(draw: ImageDraw.ImageDraw, xy: tuple[int, int], text: str, font, fill, outline, radius: int = 2):
    x, y = xy
    for dy in range(-radius, radius + 1):
        for dx in range(-radius, radius + 1):
            if dx == 0 and dy == 0:
                continue
            if abs(dx) + abs(dy) <= radius + 1:
                draw.text((x + dx, y + dy), text, font=font, fill=outline)
    draw.text((x, y), text, font=font, fill=fill)


def render_chapter_card(stem: str, top_badge: str, main_title: str, arc_label: str, arc_color: tuple[int, int, int]):
    img = Image.new("RGBA", (256, 80), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    BLUE = (0, 104, 232, 255)
    YELLOW = (255, 240, 0, 255)
    WHITE = (255, 255, 255, 255)
    BLACK = (0, 0, 0, 255)
    ARC = (*arc_color, 255)

    # Full-width horizontal accent lines (matching original BG/Chapter_1)
    draw.rectangle([0, 15, 255, 18], fill=BLUE)
    draw.rectangle([0, 39, 255, 42], fill=BLUE)

    # 1. Top-left badge ("Chapter 1" / "Tournament")
    draw_hex_bar(draw, 22, 3, 128, 29, bevel=13, fill=YELLOW, border=BLUE, bw=3)
    # 2. Main center banner
    draw_hex_bar(draw, 10, 27, 248, 55, bevel=14, fill=YELLOW, border=BLUE, bw=3)
    # 3. Bottom-right arc sub-banner
    draw_hex_bar(draw, 104, 53, 238, 76, bevel=11, fill=ARC, border=BLUE, bw=3)

    f_top = ImageFont.truetype(FONT_PATH, 14) if FONT_PATH else ImageFont.load_default()
    f_main = ImageFont.truetype(FONT_PATH, 16) if FONT_PATH else ImageFont.load_default()
    f_arc = ImageFont.truetype(FONT_PATH, 11) if FONT_PATH else ImageFont.load_default()

    # Shrink main font slightly if title is wide
    while draw.textbbox((0, 0), main_title, font=f_main)[2] > 204 and f_main.size > 11:
        f_main = ImageFont.truetype(FONT_PATH, f_main.size - 1)

    def center_x(x0: int, x1: int, txt: str, font) -> int:
        bb = draw.textbbox((0, 0), txt, font=font)
        return x0 + ((x1 - x0) - (bb[2] - bb[0])) // 2 - bb[0]

    draw_outlined_text(draw, (center_x(24, 126, top_badge, f_top), 7), top_badge, f_top, WHITE, BLACK, radius=2)
    draw_outlined_text(draw, (center_x(14, 244, main_title, f_main), 31), main_title, f_main, WHITE, BLACK, radius=2)
    draw_outlined_text(draw, (center_x(108, 234, arc_label, f_arc), 57), arc_label, f_arc, WHITE, BLACK, radius=1)

    # Crisp 4bpp-friendly alpha threshold (anti-aliased text edges stay clean via black outline)
    px = img.load()
    for y in range(80):
        for x in range(256):
            r, g, b, a = px[x, y]
            if a < 128:
                px[x, y] = (0, 0, 0, 0)
            else:
                px[x, y] = (r, g, b, 255)

    out_path = OUT_DIR / f"{stem}.png"
    img.save(out_path)


def main():
    for row in CHAPTERS:
        render_chapter_card(*row)
    print(f"Generated {len(CHAPTERS)} English chapter title cards in {OUT_DIR}")


if __name__ == "__main__":
    main()
