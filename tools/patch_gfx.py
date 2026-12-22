#!/usr/bin/env python3
"""Patch 2D NITRO graphics (NCGR/NCLR inside LZ10 .z archives) for Card Hero.

Reads replacement RGBA PNGs from assets/en/:
  - title_logo.png  -> TITLE.z (title_logo.NCGR / title_logo.NCLR, 256x128 8bpp)
                       Also clears title_shine.NCGR so no Japanese logo shimmer ghost appears.
  - AttackFirst.png -> BGFx/AttackFirst.z (256x32 8bpp)
  - BeUpLast.png    -> BGFx/BeUpLast.z    (256x32 8bpp)
  - Success.png     -> BGFx/Success.z     (256x32 4bpp)
  - Failure.png     -> BGFx/Failure.z     (256x32 4bpp)
"""
from __future__ import annotations

import struct
from pathlib import Path
from typing import Iterable

import ndspy.lz10
import ndspy.rom
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = ROOT / "assets" / "en"


def unpack_z_archive(compressed: bytes) -> list[tuple[str, bytes]]:
    dec = ndspy.lz10.decompress(compressed)
    entries: list[tuple[str, bytes]] = []
    pos = 0
    while pos + 4 <= len(dec) and dec[pos : pos + 4] != b"\x00\x00\x00\x00":
        name = dec[pos : pos + 24].split(b"\x00", 1)[0].decode("ascii")
        off, sz = struct.unpack_from("<II", dec, pos + 24)
        entries.append((name, bytes(dec[off : off + sz])))
        pos += 32
    return entries


def pack_z_archive(entries: list[tuple[str, bytes]]) -> bytes:
    header_size = len(entries) * 32 + 4
    # Align first data offset to 4 bytes (header_size is already multiple of 4)
    offset = header_size
    header = bytearray()
    body = bytearray()
    for name, data in entries:
        name_b = name.encode("ascii")
        if len(name_b) > 23:
            raise ValueError(f"Archive entry name too long: {name!r}")
        header += name_b.ljust(24, b"\x00")
        header += struct.pack("<II", offset, len(data))
        body += data
        pad = (-len(data)) & 3
        if pad:
            body += b"\x00" * pad
        offset += len(data) + pad
    header += b"\x00\x00\x00\x00"
    raw = bytes(header + body)
    return ndspy.lz10.compress(raw)


def rgb_to_bgr555(r: int, g: int, b: int) -> int:
    return ((r >> 3) & 31) | (((g >> 3) & 31) << 5) | (((b >> 3) & 31) << 10)


def quantize_rgba(img: Image.Image, max_opaque_colors: int) -> tuple[list[tuple[int, int, int]], list[list[int]]]:
    """Quantize an RGBA image to 1-bit alpha (index 0 = transparent) + <= max_opaque_colors."""
    img = img.convert("RGBA")
    w, h = img.size
    px = img.load()

    # Collect opaque pixels into a tiny strip image for Pillow's MEDIANCUT quantizer
    opaque_coords: list[tuple[int, int]] = []
    opaque_rgb: list[tuple[int, int, int]] = []
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if a >= 128:
                opaque_coords.append((x, y))
                opaque_rgb.append((r, g, b))

    indices = [[0] * w for _ in range(h)]
    if not opaque_coords:
        return [(0, 0, 0)], indices

    unique_rgb = list(dict.fromkeys(opaque_rgb))
    if len(unique_rgb) <= max_opaque_colors:
        palette = [(0, 0, 0)] + unique_rgb
        col_to_idx = {c: i + 1 for i, c in enumerate(unique_rgb)}
        for (x, y), rgb in zip(opaque_coords, opaque_rgb):
            indices[y][x] = col_to_idx[rgb]
        return palette, indices

    strip = Image.new("RGB", (len(opaque_rgb), 1))
    strip.putdata(opaque_rgb)
    q = strip.quantize(colors=max_opaque_colors, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    raw_pal = q.getpalette() or []
    used_pal = [(0, 0, 0)] + [
        (raw_pal[i * 3], raw_pal[i * 3 + 1], raw_pal[i * 3 + 2])
        for i in range(max_opaque_colors)
    ]
    q_data = list(q.getdata())
    for (x, y), qi in zip(opaque_coords, q_data):
        indices[y][x] = qi + 1
    return used_pal, indices


def encode_ncgr_nclr(
    orig_ncgr: bytes,
    orig_nclr: bytes,
    img: Image.Image,
) -> tuple[bytes, bytes]:
    """Encode an RGBA image into existing linear 1-to-1 NCGR + NCLR buffers."""
    ncgr = bytearray(orig_ncgr)
    nclr = bytearray(orig_nclr)

    rahc = ncgr.find(b"RAHC")
    if rahc < 0:
        raise ValueError("Invalid NCGR: missing RAHC chunk")
    ht, wt, gfmt = struct.unpack_from("<HHI", ncgr, rahc + 8)
    dsz, doff = struct.unpack_from("<II", ncgr, rahc + 24)
    bpp = 4 if gfmt == 3 else 8
    exp_w, exp_h = wt * 8, ht * 8
    if img.size != (exp_w, exp_h):
        raise ValueError(f"Image size {img.size} != expected {(exp_w, exp_h)}")

    max_cols = 15 if bpp == 4 else 255
    palette, indices = quantize_rgba(img, max_cols)

    # Write palette 0 into NCLR TTLP
    ttlp = nclr.find(b"TTLP")
    if ttlp < 0:
        raise ValueError("Invalid NCLR: missing TTLP chunk")
    psz, poff = struct.unpack_from("<II", nclr, ttlp + 16)
    pal_start = ttlp + 8 + poff
    for i, (r, g, b) in enumerate(palette):
        if i * 2 + 2 <= psz:
            struct.pack_into("<H", nclr, pal_start + i * 2, rgb_to_bgr555(r, g, b))

    # Write 8x8 tiles linearly into NCGR RAHC
    tile_start = rahc + 8 + doff
    tile_bytes = 32 if bpp == 4 else 64
    for ty in range(ht):
        for tx in range(wt):
            tidx = ty * wt + tx
            base = tile_start + tidx * tile_bytes
            for py in range(8):
                row = indices[ty * 8 + py]
                if bpp == 4:
                    for px_i in range(0, 8, 2):
                        lo = row[tx * 8 + px_i] & 0xF
                        hi = row[tx * 8 + px_i + 1] & 0xF
                        ncgr[base + py * 4 + (px_i // 2)] = lo | (hi << 4)
                else:
                    for px_i in range(8):
                        ncgr[base + py * 8 + px_i] = row[tx * 8 + px_i] & 0xFF

    return bytes(ncgr), bytes(nclr)


def clear_ncgr_tiles(orig_ncgr: bytes) -> bytes:
    """Zero all tile pixels in an NCGR (transparent) while preserving its header."""
    ncgr = bytearray(orig_ncgr)
    rahc = ncgr.find(b"RAHC")
    if rahc < 0:
        return orig_ncgr
    dsz, doff = struct.unpack_from("<II", ncgr, rahc + 24)
    start = rahc + 8 + doff
    ncgr[start : start + dsz] = b"\x00" * dsz
    return bytes(ncgr)


def reset_nscr_palette(orig_nscr: bytes, pal_idx: int = 0) -> bytes:
    """Set the 4-bit palette index on every tile entry in an NSCR to pal_idx."""
    nscr = bytearray(orig_nscr)
    nrcs = nscr.find(b"NRCS")
    if nrcs < 0:
        return orig_nscr
    msz, = struct.unpack_from("<I", nscr, nrcs + 16)
    base = nrcs + 20
    for i in range(msz // 2):
        val, = struct.unpack_from("<H", nscr, base + i * 2)
        val = (val & 0x0FFF) | ((pal_idx & 0xF) << 12)
        struct.pack_into("<H", nscr, base + i * 2, val)
    return bytes(nscr)


def patch_birthday_labels(rom: ndspy.rom.NintendoDSRom, verbose: bool = True) -> int:
    """Replace the baked-in 月 and 日 tiles in BIRTHDAY.z with crisp 'M' and 'D'."""
    fid = rom.filenames.idOf("BIRTHDAY.z")
    if fid is None:
        return 0
    entries = unpack_z_archive(bytes(rom.files[fid]))
    idx_map = {name.lower(): i for i, (name, _) in enumerate(entries)}
    if "bg_birthday.ncgr" not in idx_map:
        return 0

    ncgr = bytearray(entries[idx_map["bg_birthday.ncgr"]][1])
    rahc = ncgr.find(b"RAHC")
    dsz, doff = struct.unpack_from("<II", ncgr, rahc + 24)
    tile_start = rahc + 8 + doff

    # Detect background and foreground color indices from tile 390 (top of 月)
    def get_tile(tidx: int) -> list[list[int]]:
        base = tile_start + tidx * 32
        out = []
        for py in range(8):
            row = []
            for px_i in range(0, 8, 2):
                b = ncgr[base + py * 4 + (px_i // 2)]
                row.append(b & 0xF)
                row.append((b >> 4) & 0xF)
            out.append(row)
        return out

    def set_tile(tidx: int, grid: list[list[int]]) -> None:
        base = tile_start + tidx * 32
        for py in range(8):
            for px_i in range(0, 8, 2):
                lo = grid[py][px_i] & 0xF
                hi = grid[py][px_i + 1] & 0xF
                ncgr[base + py * 4 + (px_i // 2)] = lo | (hi << 4)

    # Pick bright white foreground from BG_BIRTHDAY.NCLR palette 0 and dark grey background from tile 390
    t390 = get_tile(390)
    bg_ci = t390[0][0]
    fg_ci = 1
    if "bg_birthday.nclr" in idx_map:
        bnclr = entries[idx_map["bg_birthday.nclr"]][1]
        bttlp = bnclr.find(b"TTLP")
        _, bpoff = struct.unpack_from("<II", bnclr, bttlp + 16)
        bpal = [
            ((struct.unpack_from("<H", bnclr, bttlp + 8 + bpoff + i * 2)[0] & 31) * 255 // 31,
             ((struct.unpack_from("<H", bnclr, bttlp + 8 + bpoff + i * 2)[0] >> 5) & 31) * 255 // 31,
             ((struct.unpack_from("<H", bnclr, bttlp + 8 + bpoff + i * 2)[0] >> 10) & 31) * 255 // 31)
            for i in range(16)
        ]
        fg_ci = max(range(1, 16), key=lambda i: bpal[i][0] + bpal[i][1] + bpal[i][2])

    # 8x12 crisp pixel glyphs for 'M' and 'D' spanning top tile (rows 2..7) + bottom tile (rows 0..5)
    GLYPH_M = [
        "........",
        "........",
        ".XX..XX.",
        ".XXX.XX.",
        ".XXXXXX.",
        ".XX.XXX.",
        ".XX..XX.",
        ".XX..XX.",
        ".XX..XX.",
        ".XX..XX.",
        ".XX..XX.",
        "........",
        "........",
        "........",
        "........",
        "........",
    ]
    GLYPH_D = [
        "........",
        "........",
        ".XXXXX..",
        ".XX..XX.",
        ".XX..XX.",
        ".XX..XX.",
        ".XX..XX.",
        ".XX..XX.",
        ".XX..XX.",
        ".XX..XX.",
        ".XXXXX..",
        "........",
        "........",
        "........",
        "........",
        "........",
    ]

    for (top_t, bot_t), glyph in [((390, 422), GLYPH_M), ((454, 486), GLYPH_D)]:
        # Preserve top row 0..1 of top_t and bottom rows of bot_t (in case border sits there)
        orig_top = get_tile(top_t)
        orig_bot = get_tile(bot_t)
        new_top = [[fg_ci if glyph[y][x] == "X" else (orig_top[y][x] if y < 2 else bg_ci) for x in range(8)] for y in range(8)]
        new_bot = [[fg_ci if glyph[y + 8][x] == "X" else (orig_bot[y][x] if y >= 5 else bg_ci) for x in range(8)] for y in range(8)]
        set_tile(top_t, new_top)
        set_tile(bot_t, new_bot)

    entries[idx_map["bg_birthday.ncgr"]] = (entries[idx_map["bg_birthday.ncgr"]][0], bytes(ncgr))
    rom.setFileByName("BIRTHDAY.z", pack_z_archive(entries))
    if verbose:
        print("Patched graphic: BIRTHDAY.z (月/日 -> M/D)")
    return 1


def patch_clear_label(rom: ndspy.rom.NintendoDSRom, verbose: bool = True) -> int:
    """Replace '手にいれたカード' in Clear.z (BG_Clear.NCGR/NSCR) with 'CARDS OBTAINED'."""
    fid = rom.filenames.idOf("Clear.z")
    if fid is None:
        return 0
    entries = unpack_z_archive(bytes(rom.files[fid]))
    idx_map = {name.lower(): i for i, (name, _) in enumerate(entries)}
    if "bg_clear.ncgr" not in idx_map or "bg_clear.nscr" not in idx_map or "bg_clear.nclr" not in idx_map:
        return 0

    from PIL import ImageDraw, ImageFont
    import os

    ncgr = bytearray(entries[idx_map["bg_clear.ncgr"]][1])
    nscr = bytearray(entries[idx_map["bg_clear.nscr"]][1])
    rahc = ncgr.find(b"RAHC")
    dsz, doff = struct.unpack_from("<II", ncgr, rahc + 24)
    tile_start = rahc + 8 + doff
    nrcs = nscr.find(b"NRCS")
    map_base = nrcs + 20

    # Sample box interior background color index & white text color index from tile 520 (row 19, col 8)
    def get_tile(tidx: int) -> list[list[int]]:
        base = tile_start + tidx * 32
        return [
            [(ncgr[base + py * 4 + (px_i // 2)] >> (4 if (px_i & 1) else 0)) & 0xF for px_i in range(8)]
            for py in range(8)
        ]

    def set_tile(tidx: int, grid: list[list[int]]) -> None:
        base = tile_start + tidx * 32
        for py in range(8):
            for px_i in range(0, 8, 2):
                ncgr[base + py * 4 + (px_i // 2)] = (grid[py][px_i] & 0xF) | ((grid[py][px_i + 1] & 0xF) << 4)

    # Find palette 3 colors from NCLR to pick exact dark-blue bg & bright white fg indices
    nclr = entries[idx_map["bg_clear.nclr"]][1]
    ttlp = nclr.find(b"TTLP")
    psz, poff = struct.unpack_from("<II", nclr, ttlp + 16)
    pal3_raw = nclr[ttlp + 8 + poff + 3 * 32 : ttlp + 8 + poff + 4 * 32]
    pal3 = [
        ((struct.unpack_from("<H", pal3_raw, i)[0] & 31) * 255 // 31,
         ((struct.unpack_from("<H", pal3_raw, i)[0] >> 5) & 31) * 255 // 31,
         ((struct.unpack_from("<H", pal3_raw, i)[0] >> 10) & 31) * 255 // 31)
        for i in range(0, 32, 2)
    ]
    # Sample the actual dark-navy box interior color index from row 19 tiles (most frequent color in tiles 519..534)
    from collections import Counter
    interior_counts = Counter()
    for t_i in range(519, 535):
        for row in get_tile(t_i):
            interior_counts.update(row)
    bg_ci = interior_counts.most_common(1)[0][0]
    fg_ci = max(range(1, 16), key=lambda i: pal3[i][0] + pal3[i][1] + pal3[i][2])

    # Ensure unique unflipped tiles across tx=7..24 for rows 18, 19, 20
    # Copy shared border tiles 837 (row 18) and 901 (row 20) into their own unique sequential slots
    t837 = get_tile(837)
    t901 = get_tile(901)
    for col_i in range(18):
        tx = 7 + col_i
        # Row 18: clear hflip/vflip bits (0x0C00) and assign unique tile
        cur18, = struct.unpack_from("<H", nscr, map_base + (18 * 32 + tx) * 2)
        if (cur18 & 0x3FF) == 837:
            t_new = 486 + col_i
            set_tile(t_new, t837)
            struct.pack_into("<H", nscr, map_base + (18 * 32 + tx) * 2, (cur18 & 0xF000) | t_new)
        else:
            struct.pack_into("<H", nscr, map_base + (18 * 32 + tx) * 2, cur18 & 0xF3FF)
        # Row 19: clear hflip/vflip bits
        cur19, = struct.unpack_from("<H", nscr, map_base + (19 * 32 + tx) * 2)
        struct.pack_into("<H", nscr, map_base + (19 * 32 + tx) * 2, cur19 & 0xF3FF)
        # Row 20: clear hflip/vflip bits and assign unique tile
        cur20, = struct.unpack_from("<H", nscr, map_base + (20 * 32 + tx) * 2)
        if (cur20 & 0x3FF) == 901:
            t_new = 550 + col_i
            set_tile(t_new, t901)
            struct.pack_into("<H", nscr, map_base + (20 * 32 + tx) * 2, (cur20 & 0xF000) | t_new)
        else:
            struct.pack_into("<H", nscr, map_base + (20 * 32 + tx) * 2, cur20 & 0xF3FF)

    # Render crisp 144x24 mask with 'CARDS OBTAINED' centered inside the 144px box (tx=7..24)
    txt_img = Image.new("L", (144, 24), 0)
    draw = ImageDraw.Draw(txt_img)
    fp = r"C:\Windows\Fonts\arialbd.ttf"
    font = ImageFont.truetype(fp, 12) if os.path.exists(fp) else ImageFont.load_default()
    label = "CARDS OBTAINED"
    bb = draw.textbbox((0, 0), label, font=font)
    tx0 = (144 - (bb[2] - bb[0])) // 2 - bb[0]
    ty0 = (24 - (bb[3] - bb[1])) // 2 - bb[1]
    draw.text((tx0, ty0), label, font=font, fill=255)
    tpx = txt_img.load()

    for row_off, ty in enumerate((18, 19, 20)):
        for col_i in range(18):
            tx = 7 + col_i
            entry, = struct.unpack_from("<H", nscr, map_base + (ty * 32 + tx) * 2)
            tidx = entry & 0x3FF
            grid = get_tile(tidx)
            for py in range(8):
                gy = row_off * 8 + py
                # Preserve top cyan border (gy <= 3) and bottom cyan border (gy >= 20)
                if 4 <= gy <= 19:
                    for px_i in range(8):
                        gx = col_i * 8 + px_i
                        # Preserve left cyan border (gx <= 3) and right cyan border (gx >= 140)
                        if 4 <= gx <= 139:
                            grid[py][px_i] = fg_ci if tpx[gx, gy] >= 120 else bg_ci
            set_tile(tidx, grid)

    entries[idx_map["bg_clear.ncgr"]] = (entries[idx_map["bg_clear.ncgr"]][0], bytes(ncgr))
    entries[idx_map["bg_clear.nscr"]] = (entries[idx_map["bg_clear.nscr"]][0], bytes(nscr))
    rom.setFileByName("Clear.z", pack_z_archive(entries))
    if verbose:
        print("Patched graphic: Clear.z (手にいれたカード -> CARDS OBTAINED)")
    return 1


# (rom_path, base_name_lower, png_rel_path, clear_shine_entry_lower_or_None, reset_nscr_pal0)
GFX_PATCHES: list[tuple[str, str, str, str | None, bool]] = [
    ("TITLE.z", "title_bg", "title_bg.png", None, False),
    ("TITLE.z", "title_logo", "title_logo.png", "title_shine.ncgr", False),
    ("BGFx/AttackFirst.z", "attackfirst", "AttackFirst.png", None, False),
    ("BGFx/BeUpLast.z", "beuplast", "BeUpLast.png", None, False),
    ("BGFx/Success.z", "success", "Success.png", None, False),
    ("BGFx/Failure.z", "failure", "Failure.png", None, False),
] + [
    (f"BG/Chapter_{n}.z", f"chapter_{n}", f"chapters/Chapter_{n}.png", None, True)
    for n in range(1, 11)
] + [
    (f"BG/Chapter_11_{n}.z", f"chapter_11_{n}", f"chapters/Chapter_11_{n}.png", None, True)
    for n in range(1, 15)
]


def patch_rom_graphics(
    rom: ndspy.rom.NintendoDSRom,
    assets_dir: Path = ASSETS_DIR,
    verbose: bool = True,
) -> int:
    """Patch all available English PNGs from assets_dir into the NDS ROM."""
    if not assets_dir.exists():
        return 0
    patched = 0
    for rom_path, base, png_rel, clear_extra, reset_pal in GFX_PATCHES:
        png_path = assets_dir / png_rel
        if not png_path.exists():
            continue
        fid = rom.filenames.idOf(rom_path)
        if fid is None:
            continue
        entries = unpack_z_archive(bytes(rom.files[fid]))
        idx_map = {name.lower(): i for i, (name, _) in enumerate(entries)}
        ncgr_k = f"{base}.ncgr"
        nclr_k = f"{base}.nclr"
        nscr_k = f"{base}.nscr"
        if ncgr_k not in idx_map or nclr_k not in idx_map:
            raise ValueError(f"{rom_path}: missing {ncgr_k} or {nclr_k}")

        img = Image.open(png_path)
        new_ncgr, new_nclr = encode_ncgr_nclr(
            entries[idx_map[ncgr_k]][1],
            entries[idx_map[nclr_k]][1],
            img,
        )
        entries[idx_map[ncgr_k]] = (entries[idx_map[ncgr_k]][0], new_ncgr)
        entries[idx_map[nclr_k]] = (entries[idx_map[nclr_k]][0], new_nclr)

        if reset_pal and nscr_k in idx_map:
            entries[idx_map[nscr_k]] = (
                entries[idx_map[nscr_k]][0],
                reset_nscr_palette(entries[idx_map[nscr_k]][1], 0),
            )

        if clear_extra and clear_extra in idx_map:
            ci = idx_map[clear_extra]
            entries[ci] = (entries[ci][0], clear_ncgr_tiles(entries[ci][1]))

        rom.setFileByName(rom_path, pack_z_archive(entries))
        patched += 1
        if verbose:
            print(f"Patched graphic: {rom_path} <- {png_rel}")

    patched += patch_birthday_labels(rom, verbose=verbose)
    patched += patch_clear_label(rom, verbose=verbose)
    return patched
