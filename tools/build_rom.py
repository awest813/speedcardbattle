#!/usr/bin/env python3
"""Build a translated Nintendo DS ROM for Kousoku Card Battle: Card Hero.

Reads UTF-8 translation files from translations/<lang>/<filename>.txt using a
simple key/value text format:

    === key_name
    English text with \n escapes and <tags> preserved.

Falls back to the original Japanese message for any key not translated.
Rebuilds the ROM with ndspy, keeping the original 64 MiB ROM size.
"""
from __future__ import annotations

import argparse
import os
import re
import struct
import sys
from pathlib import Path

import ndspy.rom

from patch_gfx import ASSETS_DIR, patch_rom_graphics

ROOT = Path(__file__).resolve().parent.parent
ORIGINAL_ROM = ROOT / "Kousoku Card Battle - Card Hero (Japan).nds"
WORK = ROOT / "work"
EXTRACTED_JP = ROOT / "extracted" / "rom" / "Msg" / "jp"
TRANS_DIR = ROOT / "translations" / "en"

TARGET_SIZE = 64 * 1024 * 1024

# Dialogue-box entries use LD937721.DAT (2-byte Shift-JIS bitmap font), which
# ignores 1-byte ASCII spaces (0x20). Converting visible ASCII spaces to U+3000
# (Shift-JIS 0x8140) gives clean 1-cell word spacing while keeping editable
# ASCII spaces in translations/en/*.txt.
DIALOGUE_TAG_RE = re.compile(r"<(?:f |f_nm|f3d|k>|p>|center>|l_l>|s )")
TAG_SPLIT_RE = re.compile(r"(<[^<>]*>)")


def apply_dialogue_word_spaces(text: str) -> str:
    if not DIALOGUE_TAG_RE.search(text):
        return text
    parts = TAG_SPLIT_RE.split(text)
    for i in range(0, len(parts), 2):
        parts[i] = parts[i].replace(" ", "\u3000")
    return "".join(parts)


def parse_msg_file(data: bytes) -> list[tuple[str, str]]:
    """Parse a Card Hero message file (key\\0Shift-JIS text\\0 ... \\0)."""
    pairs: list[tuple[str, str]] = []
    i = 0
    while i < len(data):
        j = data.find(b"\0", i)
        if j < 0:
            j = len(data)
        key_bytes = data[i:j]
        if key_bytes == b"":
            break
        key = key_bytes.decode("ascii", "replace")
        i = j + 1
        j = data.find(b"\0", i)
        if j < 0:
            j = len(data)
        text = data[i:j].decode("cp932", "replace")
        i = j + 1
        pairs.append((key, text))
    return pairs


def serialize_msg_file(pairs: list[tuple[str, str]]) -> bytes:
    out = bytearray()
    for key, text in pairs:
        out += key.encode("ascii")
        out.append(0)
        out += text.encode("cp932")
        out.append(0)
    out.append(0)
    return bytes(out)


def parse_translation_file(path: Path) -> dict[str, str]:
    """Read `=== key` blocks from a UTF-8 translation file."""
    text = path.read_text(encoding="utf-8-sig")
    entries: dict[str, str] = {}
    key: str | None = None
    buf: list[str] = []

    def flush() -> None:
        if key is not None:
            value = "\n".join(buf).strip("\n")
            entries[key] = value

    for raw_line in text.splitlines():
        if raw_line.startswith("=== "):
            flush()
            key = raw_line[4:].strip()
            buf = []
        else:
            if key is not None:
                buf.append(raw_line)
    flush()

    # Decode the two-character escape sequences we use in translation files.
    return {
        k: v.replace("\\n", "\n").replace("\\t", "\t")
        for k, v in entries.items()
    }


def load_translations(lang_dir: Path) -> dict[str, dict[str, str]]:
    result: dict[str, dict[str, str]] = {}
    if not lang_dir.exists():
        return result
    for path in sorted(lang_dir.glob("*.txt")):
        result[path.stem] = parse_translation_file(path)
    return result


def crc16_modbus(data: bytes) -> int:
    crc = 0xFFFF
    for b in data:
        crc ^= b
        for _ in range(8):
            crc = ((crc >> 1) ^ 0xA001) if (crc & 1) else (crc >> 1)
    return crc


def patch_icon_banner(rom: ndspy.rom.NintendoDSRom) -> None:
    """Set English DS Home Menu banner title (EN/FR/DE/IT/ES slots) and update CRC16."""
    banner = bytearray(rom.iconBanner)
    if len(banner) < 0x840:
        return
    en_title = "Speed Card Battle:\nCard Hero\nNintendo".encode("utf-16-le")
    en_slot = en_title.ljust(0x100, b"\x00")[:0x100]
    # Slot 0 (0x240) is JP; slots 1..5 (0x340..0x840) are EN, FR, DE, IT, ES.
    for slot in range(1, 6):
        off = 0x240 + slot * 0x100
        banner[off : off + 0x100] = en_slot
    # Recalculate NDS banner CRC16 over 0x020..0x840.
    crc = crc16_modbus(bytes(banner[0x20:0x840]))
    struct.pack_into("<H", banner, 0x02, crc)
    rom.iconBanner = bytes(banner)


def build(lang_dir: Path, out_rom: Path, verbose: bool = True) -> None:
    if not ORIGINAL_ROM.exists():
        raise SystemExit(f"Original ROM not found: {ORIGINAL_ROM}")

    translations = load_translations(lang_dir)
    rom = ndspy.rom.NintendoDSRom.fromFile(str(ORIGINAL_ROM))

    total_keys = 0
    translated_keys = 0
    changed_files = 0
    # Patch both the kanji (jp) and kana (kn) message banks so the in-game
    # "kanji / hiragana" reading option shows English either way.
    for lang in ("jp", "kn"):
        lang_root = ROOT / "extracted" / "rom" / "Msg" / lang
        if not lang_root.exists():
            continue
        for jp_path in sorted(lang_root.glob("*.txt")):
            stem = jp_path.stem
            original_pairs = parse_msg_file(jp_path.read_bytes())
            if lang == "jp":
                total_keys += len(original_pairs)
            overrides = translations.get(stem, {})
            if not overrides:
                continue

            known_keys = {k for k, _ in original_pairs}
            if lang == "jp":
                for key in overrides:
                    if key not in known_keys:
                        print(f"WARNING: {stem}: unknown key {key!r} ignored", file=sys.stderr)

            new_pairs: list[tuple[str, str]] = []
            for key, text in original_pairs:
                if key in overrides:
                    text = apply_dialogue_word_spaces(overrides[key])
                    if lang == "jp":
                        translated_keys += 1
                new_pairs.append((key, text))

            new_data = serialize_msg_file(new_pairs)
            if new_data != jp_path.read_bytes():
                rom.setFileByName(f"Msg/{lang}/{jp_path.name}", new_data)
                changed_files += 1

    patched_gfx = patch_rom_graphics(rom, ASSETS_DIR, verbose=verbose)
    patch_icon_banner(rom)

    data = rom.save()
    if len(data) > TARGET_SIZE:
        raise SystemExit(f"Built ROM too large: {len(data)} > {TARGET_SIZE}")
    data = data + b"\xff" * (TARGET_SIZE - len(data))
    out_rom.parent.mkdir(parents=True, exist_ok=True)
    out_rom.write_bytes(data)
    if verbose:
        print(
            f"Built {out_rom} ({len(data)} bytes), changed {changed_files} message files, "
            f"patched {patched_gfx} graphic archives, "
            f"translated {translated_keys}/{total_keys} entries "
            f"({translated_keys * 100.0 / total_keys:.1f}%)."
        )


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang-dir", type=Path, default=TRANS_DIR)
    ap.add_argument("--out", type=Path, default=ROOT / "Card Hero (English).nds")
    args = ap.parse_args()
    build(args.lang_dir, args.out)


if __name__ == "__main__":
    main()
