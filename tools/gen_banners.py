"""Generate pixel-art English battle banners matching Card Hero's native BGFx style.

Outputs 256x32 RGBA PNGs in assets/en/ (mapped to y=80..112 in the 256x256 BGFx screens):
  - AttackFirst.png : "FIRST TURN" (orange-gold chrome + black bevel + cyan/yellow glow, matching USER TURN)
  - BeUpLast.png    : "2ND TURN"   (blue-white chrome + black bevel + cyan/yellow glow, matching BeUpLast)
  - Success.png     : "SUCCESS!"   (gold-orange chrome + black bevel + cyan/red glow, matching WIN!)
  - Failure.png     : "FAILED!"    (sky-gold chrome + black bevel + cyan/red glow, matching DRAW!)
"""
import os
from PIL import Image, ImageDraw, ImageFont

os.makedirs('assets/en', exist_ok=True)

# 5x7 bold geometric arcade glyphs (scaled 3x -> 15x21, with 45-degree chamfered corners like USER TURN / WIN!)
GLYPHS = {
    'A': [
        '.XXX.',
        'X...X',
        'X...X',
        'XXXXX',
        'X...X',
        'X...X',
        'X...X',
    ],
    'C': [
        '.XXXX',
        'X....',
        'X....',
        'X....',
        'X....',
        'X....',
        '.XXXX',
    ],
    'D': [
        'XXXX.',
        'X...X',
        'X...X',
        'X...X',
        'X...X',
        'X...X',
        'XXXX.',
    ],
    'E': [
        'XXXXX',
        'X....',
        'X....',
        'XXXX.',
        'X....',
        'X....',
        'XXXXX',
    ],
    'F': [
        'XXXXX',
        'X....',
        'X....',
        'XXXX.',
        'X....',
        'X....',
        'X....',
    ],
    'I': [
        'XXXXX',
        '..X..',
        '..X..',
        '..X..',
        '..X..',
        '..X..',
        'XXXXX',
    ],
    'L': [
        'X....',
        'X....',
        'X....',
        'X....',
        'X....',
        'X....',
        'XXXXX',
    ],
    'N': [
        'X...X',
        'XX..X',
        'X.X.X',
        'X..XX',
        'X...X',
        'X...X',
        'X...X',
    ],
    'R': [
        'XXXX.',
        'X...X',
        'X...X',
        'XXXX.',
        'X..X.',
        'X...X',
        'X...X',
    ],
    'S': [
        '.XXXX',
        'X....',
        'X....',
        '.XXX.',
        '....X',
        '....X',
        'XXXX.',
    ],
    'T': [
        'XXXXX',
        '..X..',
        '..X..',
        '..X..',
        '..X..',
        '..X..',
        '..X..',
    ],
    'U': [
        'X...X',
        'X...X',
        'X...X',
        'X...X',
        'X...X',
        'X...X',
        '.XXX.',
    ],
    '1': [
        '..XX.',
        '.XXX.',
        '..XX.',
        '..XX.',
        '..XX.',
        '..XX.',
        'XXXXX',
    ],
    '2': [
        '.XXX.',
        'X...X',
        '....X',
        '..XX.',
        '.X...',
        'X....',
        'XXXXX',
    ],
    '!': [
        '.XX..',
        '.XX..',
        '.XX..',
        '.XX..',
        '.XX..',
        '.....',
        '.XX..',
    ],
    ' ': [
        '...',
        '...',
        '...',
        '...',
        '...',
        '...',
        '...',
    ],
}

def lerp_color(stops, t):
    t = max(0.0, min(1.0, t))
    pos = t * (len(stops) - 1)
    i = int(pos)
    if i >= len(stops) - 1:
        return stops[-1]
    f = pos - i
    c1, c2 = stops[i], stops[i + 1]
    return tuple(int(c1[k] + (c2[k] - c1[k]) * f) for k in range(3))

def render_banner(text, out_path, grad_stops, inner_outline, outer_outline, sx=3, sy=3, tracking=3):
    # Compute total width
    glyph_imgs = []
    for ch in text:
        pat = GLYPHS[ch]
        w = len(pat[0]) * sx
        h = len(pat) * sy
        glyph_imgs.append((pat, w, h))
    total_w = sum(w for _, w, _ in glyph_imgs) + tracking * (len(glyph_imgs) - 1)
    h = 7 * sy  # 21px tall inside 32px canvas
    ox = (256 - total_w) // 2
    oy = (32 - h) // 2 - 1

    # Build solid letter mask (256x32)
    mask = [[False] * 256 for _ in range(32)]
    cx = ox
    for pat, gw, gh in glyph_imgs:
        for r, row in enumerate(pat):
            for c, ch in enumerate(row):
                if ch == 'X':
                    for dy in range(sy):
                        for dx in range(sx):
                            x = cx + c * sx + dx
                            y = oy + r * sy + dy
                            if 0 <= x < 256 and 0 <= y < 32:
                                mask[y][x] = True
        cx += gw + tracking

    def dilate(src, radius, dirs=None):
        dst = [[False] * 256 for _ in range(32)]
        for y in range(32):
            for x in range(256):
                if src[y][x]:
                    if dirs:
                        for dx, dy in dirs:
                            nx, ny = x + dx, y + dy
                            if 0 <= nx < 256 and 0 <= ny < 32:
                                dst[ny][nx] = True
                    else:
                        for dy in range(-radius, radius + 1):
                            for dx in range(-radius, radius + 1):
                                if abs(dx) + abs(dy) <= radius + (1 if radius >= 2 else 0):
                                    nx, ny = x + dx, y + dy
                                    if 0 <= nx < 256 and 0 <= ny < 32:
                                        dst[ny][nx] = True
        return dst

    # Layers:
    # 1. Drop shadow / thick black bevel (offset +1,+2 and 1px outline)
    black_dirs = [(dx, dy) for dy in range(-1, 3) for dx in range(-1, 3)]
    black_mask = dilate(mask, 1, black_dirs)
    # 2. Inner bright outline (cyan) around black_mask
    inner_dirs = [(dx, dy) for dy in (-1, 0, 1) for dx in (-1, 0, 1)]
    inner_mask = dilate(black_mask, 1, inner_dirs)
    # 3. Outer glow outline (yellow or red) around inner_mask
    outer_mask = dilate(inner_mask, 1, inner_dirs)

    img = Image.new('RGBA', (256, 32), (0, 0, 0, 0))
    px = img.load()
    for y in range(32):
        for x in range(256):
            if outer_mask[y][x]:
                px[x, y] = (*outer_outline, 255)
            if inner_mask[y][x]:
                px[x, y] = (*inner_outline, 255)
            if black_mask[y][x]:
                px[x, y] = (0, 0, 0, 255)
            if mask[y][x]:
                t = (y - oy) / max(1, h - 1)
                col = lerp_color(grad_stops, t)
                px[x, y] = (*col, 255)
    img.save(out_path)
    print(f'Saved {out_path} ({text!r}, width={total_w}px)')

# 1. AttackFirst: orange-red-white metallic chrome + cyan + yellow glow (matches USER TURN & original AttackFirst)
render_banner(
    'FIRST TURN',
    'assets/en/AttackFirst.png',
    grad_stops=[(255, 120, 0), (255, 220, 80), (255, 255, 240), (255, 90, 0), (190, 25, 0)],
    inner_outline=(0, 240, 255),
    outer_outline=(255, 255, 80),
)

# 2. BeUpLast: royal-blue-white chrome + cyan + yellow glow (matches original BeUpLast)
render_banner(
    '2ND TURN',
    'assets/en/BeUpLast.png',
    grad_stops=[(0, 90, 255), (100, 210, 255), (255, 255, 255), (0, 110, 255), (0, 40, 190)],
    inner_outline=(0, 240, 255),
    outer_outline=(255, 255, 80),
)

# 3. Success: gold-orange-red chrome + cyan + red outline (matches WIN! & original Success; 4bpp friendly)
render_banner(
    'SUCCESS!',
    'assets/en/Success.png',
    grad_stops=[(255, 160, 0), (255, 240, 80), (255, 255, 240), (255, 100, 0), (220, 20, 0)],
    inner_outline=(0, 240, 255),
    outer_outline=(255, 20, 0),
)

# 4. Failure: sky-blue top + white horizon + gold-bronze bottom + cyan + red outline (matches DRAW! & original Failure; 4bpp friendly)
render_banner(
    'FAILED!',
    'assets/en/Failure.png',
    grad_stops=[(0, 140, 255), (140, 230, 255), (255, 255, 255), (235, 200, 60), (150, 115, 20)],
    inner_outline=(0, 240, 255),
    outer_outline=(255, 20, 0),
)
