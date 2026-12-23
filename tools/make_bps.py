#!/usr/bin/env python3
"""Create a 100% spec-compliant BPS1 patch between original and translated ROMs.

Usage: python tools/make_bps.py <original.nds> <translated.nds> <out.bps>

Uses SourceRead for identical same-offset runs and relocated SourceCopy using
a 512-byte sector index so shifted NDS FAT files compress to a ~1 MB patch
compatible with FLIPS, beat, RomPatcher.js, Delta, and TWiLight Menu++.
"""
import sys
import zlib
from pathlib import Path

BLOCK = 512


def varint_encode(n: int) -> bytes:
    out = bytearray()
    while True:
        b = n & 0x7F
        n >>= 7
        if n:
            out.append(b | 0x80)
        else:
            out.append(b)
            break
    return bytes(out)


def varint_decode(data: bytes, pos: int):
    n = 0
    shift = 0
    while True:
        b = data[pos]
        pos += 1
        n |= (b & 0x7F) << shift
        if not (b & 0x80):
            break
        shift += 7
    return n, pos


def signed_encode(offset: int) -> bytes:
    enc = (offset << 1) if offset >= 0 else ((-offset) << 1) | 1
    return varint_encode(enc)


def signed_decode(data: bytes, pos: int):
    enc, pos = varint_decode(data, pos)
    offset = (enc >> 1) * (-1 if (enc & 1) else 1)
    return offset, pos


def encode(source: bytes, target: bytes) -> bytes:
    patch = bytearray(b"BPS1")
    patch += varint_encode(len(source))
    patch += varint_encode(len(target))
    patch += varint_encode(0)  # no metadata

    ns = len(source)
    nt = len(target)

    # Index 512-byte aligned sectors in source for fast shifted-file matching.
    # Keep first occurrence (plus overwrite only if non-empty/non-0xFF so we
    # don't waste time on padding blocks).
    sector_map: dict[bytes, int] = {}
    for off in range(0, ns - BLOCK + 1, BLOCK):
        blk = source[off : off + BLOCK]
        if blk not in sector_map:
            sector_map[blk] = off

    def emit_cmd(action: int, length: int) -> None:
        patch.extend(varint_encode(((length - 1) << 2) | action))

    out = 0
    src_rel = 0  # official BPS1 sourceRelativeOffset
    pending_read_start = -1

    def flush_target_read(end_pos: int) -> None:
        nonlocal pending_read_start
        if pending_read_start >= 0:
            length = end_pos - pending_read_start
            if length > 0:
                emit_cmd(1, length)  # TargetRead
                patch.extend(target[pending_read_start:end_pos])
            pending_read_start = -1

    while out < nt:
        # 1. Check same-offset SourceRead run (fast block-level check first).
        if out < ns and source[out] == target[out]:
            # Measure identical run
            run = 0
            # Fast-forward in BLOCK chunks
            while (
                out + run + BLOCK <= nt
                and out + run + BLOCK <= ns
                and source[out + run : out + run + BLOCK]
                == target[out + run : out + run + BLOCK]
            ):
                run += BLOCK
            while (
                out + run < nt
                and out + run < ns
                and source[out + run] == target[out + run]
            ):
                run += 1
            if run >= 8 or pending_read_start < 0:
                flush_target_read(out)
                emit_cmd(0, run)  # SourceRead (uses outputOffset, does NOT touch src_rel)
                out += run
                continue

        # 2. Check relocated 512-byte aligned sector match via SourceCopy.
        if (out % BLOCK == 0) and (out + BLOCK <= nt):
            blk = target[out : out + BLOCK]
            match_off = sector_map.get(blk)
            if match_off is not None:
                run = BLOCK
                while (
                    out + run + BLOCK <= nt
                    and match_off + run + BLOCK <= ns
                    and source[match_off + run : match_off + run + BLOCK]
                    == target[out + run : out + run + BLOCK]
                ):
                    run += BLOCK
                while (
                    out + run < nt
                    and match_off + run < ns
                    and source[match_off + run] == target[out + run]
                ):
                    run += 1
                flush_target_read(out)
                emit_cmd(2, run)  # SourceCopy
                patch.extend(signed_encode(match_off - src_rel))
                src_rel = match_off + run
                out += run
                continue

        # 3. Otherwise accumulate into TargetRead (advance to next 512B boundary
        # or byte-by-byte until a match is found).
        if pending_read_start < 0:
            pending_read_start = out
        if out % BLOCK == 0 and out + BLOCK <= nt:
            # No sector match at this 512B boundary; check if same-offset starts inside
            out += 1
        else:
            out += 1

    flush_target_read(nt)

    patch += zlib.crc32(source).to_bytes(4, "little")
    patch += zlib.crc32(target).to_bytes(4, "little")
    patch += zlib.crc32(bytes(patch)).to_bytes(4, "little")
    return bytes(patch)


def decode(source: bytes, patch: bytes) -> bytes:
    """Strict official BPS1 specification reference decoder."""
    assert patch[:4] == b"BPS1", "invalid BPS magic"
    pos = 4
    src_size, pos = varint_decode(patch, pos)
    tgt_size, pos = varint_decode(patch, pos)
    meta_size, pos = varint_decode(patch, pos)
    pos += meta_size
    assert src_size == len(source), f"source size mismatch: {src_size} != {len(source)}"

    target = bytearray()
    src_rel = 0
    tgt_rel = 0
    end_pos = len(patch) - 12

    while pos < end_pos:
        data, pos = varint_decode(patch, pos)
        action = data & 3
        length = (data >> 2) + 1
        if action == 0:  # SourceRead: copies from source[outputOffset]
            out_off = len(target)
            target.extend(source[out_off : out_off + length])
        elif action == 1:  # TargetRead: copies literal bytes from patch
            target.extend(patch[pos : pos + length])
            pos += length
        elif action == 2:  # SourceCopy: updates src_rel += offset, then += length
            offset, pos = signed_decode(patch, pos)
            src_rel += offset
            assert 0 <= src_rel and src_rel + length <= src_size, "SourceCopy OOB"
            target.extend(source[src_rel : src_rel + length])
            src_rel += length
        elif action == 3:  # TargetCopy: updates tgt_rel += offset, then += length
            offset, pos = signed_decode(patch, pos)
            tgt_rel += offset
            for _ in range(length):
                target.append(target[tgt_rel])
                tgt_rel += 1

    assert len(target) == tgt_size, f"target size mismatch: {len(target)} != {tgt_size}"
    src_crc = int.from_bytes(patch[pos : pos + 4], "little")
    tgt_crc = int.from_bytes(patch[pos + 4 : pos + 8], "little")
    patch_crc = int.from_bytes(patch[pos + 8 : pos + 12], "little")
    assert zlib.crc32(source) == src_crc, "source checksum mismatch"
    assert zlib.crc32(bytes(target)) == tgt_crc, "target checksum mismatch"
    assert zlib.crc32(patch[: pos + 8]) == patch_crc, "patch checksum mismatch"
    return bytes(target)


def main():
    orig = Path(sys.argv[1]).read_bytes()
    translated = Path(sys.argv[2]).read_bytes()
    out = Path(sys.argv[3])
    patch = encode(orig, translated)
    rebuilt = decode(orig, patch)
    assert rebuilt == translated, "BPS round-trip failed"
    out.write_bytes(patch)
    print(
        f"Wrote {out} ({len(patch):,} bytes); strict BPS1 round-trip verified. "
        f"target={len(translated):,} bytes"
    )


if __name__ == "__main__":
    main()
