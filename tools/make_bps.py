#!/usr/bin/env python3
"""Create a BPS patch between the original ROM and a translated ROM.

Usage: python tools/make_bps.py <original.nds> <translated.nds> <out.bps>

The encoder emits sourceCopy runs for identical regions and targetRead runs
for changed regions. A built-in decoder round-trips the result to verify it.
"""
import sys
import zlib
from pathlib import Path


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

    src_rel = 0
    out = 0
    gap = 0  # out - src_rel
    n = len(target)
    ns = len(source)

    def cmd(action, length):
        patch.extend(varint_encode(((length - 1) << 2) | action))

    while out < n:
        if out < ns and source[out] == target[out]:
            length = 0
            while (out + length < n and out + length < ns
                   and source[out + length] == target[out + length]):
                length += 1
            cmd(2, length)  # sourceCopy
            patch.extend(signed_encode(gap))
            src_rel += length
            out += length
        else:
            length = 0
            while out + length < n and not (
                out + length < ns and source[out + length] == target[out + length]
            ):
                length += 1
            cmd(1, length)  # targetRead
            patch.extend(target[out:out + length])
            out += length
            gap += length

    patch += zlib.crc32(source).to_bytes(4, "little")
    patch += zlib.crc32(target).to_bytes(4, "little")
    patch += zlib.crc32(bytes(patch)).to_bytes(4, "little")
    return bytes(patch)


def decode(source: bytes, patch: bytes) -> bytes:
    assert patch[:4] == b"BPS1"
    pos = 4
    src_size, pos = varint_decode(patch, pos)
    tgt_size, pos = varint_decode(patch, pos)
    meta_size, pos = varint_decode(patch, pos)
    pos += meta_size
    assert src_size == len(source)
    target = bytearray()
    src_rel = 0
    out_rel = 0
    while out_rel < tgt_size:
        data, pos = varint_decode(patch, pos)
        action = data & 3
        length = (data >> 2) + 1
        if action == 0:  # sourceRead
            target.extend(source[src_rel:src_rel + length])
            src_rel += length
            out_rel += length
        elif action == 1:  # targetRead
            target.extend(patch[pos:pos + length])
            pos += length
            out_rel += length
        elif action == 2:  # sourceCopy
            offset, pos = signed_decode(patch, pos)
            addr = src_rel + offset
            for _ in range(length):
                target.append(source[addr])
                addr += 1
            src_rel += length
            out_rel += length
        elif action == 3:  # targetCopy
            offset, pos = signed_decode(patch, pos)
            addr = out_rel + offset
            for _ in range(length):
                target.append(target[addr])
                addr += 1
            out_rel += length
    # checksums
    src_crc = int.from_bytes(patch[pos:pos + 4], "little"); pos += 4
    tgt_crc = int.from_bytes(patch[pos:pos + 4], "little"); pos += 4
    patch_crc = int.from_bytes(patch[pos:pos + 4], "little"); pos += 4
    assert zlib.crc32(source) == src_crc, "source checksum"
    assert zlib.crc32(bytes(target)) == tgt_crc, "target checksum"
    assert zlib.crc32(patch[:pos - 4]) == patch_crc, "patch checksum"
    return bytes(target)


def main():
    orig = Path(sys.argv[1]).read_bytes()
    translated = Path(sys.argv[2]).read_bytes()
    out = Path(sys.argv[3])
    patch = encode(orig, translated)
    # verify round trip
    rebuilt = decode(orig, patch)
    assert rebuilt == translated, "BPS round-trip failed"
    out.write_bytes(patch)
    print(f"Wrote {out} ({len(patch)} bytes); round-trip verified. "
          f"target={len(translated)} bytes")


if __name__ == "__main__":
    main()
