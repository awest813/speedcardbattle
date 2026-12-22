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


# (rom_path, base_name_lower, png_filename, clear_shine_entry_lower_or_None)
GFX_PATCHES: list[tuple[str, str, str, str | None]] = [
    ("TITLE.z", "title_bg", "title_bg.png", None),
    ("TITLE.z", "title_logo", "title_logo.png", "title_shine.ncgr"),
    ("BGFx/AttackFirst.z", "attackfirst", "AttackFirst.png", None),
    ("BGFx/BeUpLast.z", "beuplast", "BeUpLast.png", None),
    ("BGFx/Success.z", "success", "Success.png", None),
    ("BGFx/Failure.z", "failure", "Failure.png", None),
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
    for rom_path, base, png_name, clear_extra in GFX_PATCHES:
        png_path = assets_dir / png_name
        if not png_path.exists():
            continue
        fid = rom.filenames.idOf(rom_path)
        if fid is None:
            continue
        entries = unpack_z_archive(bytes(rom.files[fid]))
        idx_map = {name.lower(): i for i, (name, _) in enumerate(entries)}
        ncgr_k = f"{base}.ncgr"
        nclr_k = f"{base}.nclr"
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

        if clear_extra and clear_extra in idx_map:
            ci = idx_map[clear_extra]
            entries[ci] = (entries[ci][0], clear_ncgr_tiles(entries[ci][1]))

        rom.setFileByName(rom_path, pack_z_archive(entries))
        patched += 1
        if verbose:
            print(f"Patched graphic: {rom_path} <- {png_name}")
    return patched
