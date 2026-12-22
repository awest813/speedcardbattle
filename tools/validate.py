#!/usr/bin/env python3
"""Validate translations/en/*.txt against source/jp/*.txt.

Checks:
- key sets/order match exactly
- <...> tag sequence preserved
- printf placeholders and <pl> preserved
- no leftover Japanese (except U+3000 padding)
- line width warnings
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "source" / "jp"
EN = ROOT / "translations" / "en"

TAG = re.compile(r"<[^<>]*>")
# Pacing / name-substitution tags may legitimately differ in English.
SOFT = {"<k>", "<p>", "<pl>"}
PLACE = re.compile(r"%(?:\d+)?[sd]")
JP = re.compile(r"[\u3040-\u30ff\u4e00-\u9fff\uff01-\uff5e]")  # kana/kanji/fullwidth forms (not U+3000)


def parse_blocks(path: Path):
    text = path.read_text(encoding="utf-8-sig")
    entries = {}
    order = []
    key = None
    buf = []

    def flush():
        if key is not None:
            entries[key] = "\n".join(buf).strip("\n")

    for line in text.splitlines():
        if line.startswith("=== "):
            flush()
            key = line[4:].strip()
            order.append(key)
            buf = []
        elif key is not None:
            buf.append(line)
    flush()
    return entries, order


def main():
    problems = []
    warnings = []
    total = 0
    done = 0
    for src in sorted(SRC.glob("*.txt")):
        en = EN / src.name
        s_entries, s_order = parse_blocks(src)
        total += len(s_order)
        if not en.exists():
            continue
        done += len(s_order)
        e_entries, e_order = parse_blocks(en)
        if s_order != e_order:
            missing = [k for k in s_order if k not in e_entries]
            extra = [k for k in e_order if k not in s_entries]
            problems.append(f"{src.name}: key mismatch missing={missing[:5]} extra={extra[:5]} order_diff={s_order != e_order and not missing and not extra}")
            continue
        for k in s_order:
            sv = s_entries[k]
            ev = e_entries.get(k, "")
            st = [t for t in TAG.findall(sv) if t not in SOFT]
            et = [t for t in TAG.findall(ev) if t not in SOFT]
            if st != et:
                problems.append(f"{src.name}:{k}: tag sequence differs\n  src={st}\n  en ={et}")
            sp = sorted(PLACE.findall(sv))
            ep = sorted(PLACE.findall(ev))
            if sp != ep:
                problems.append(f"{src.name}:{k}: placeholders differ src={sp} en={ep}")
            if sv.count("<pl>") and not ev.count("<pl>"):
                problems.append(f"{src.name}:{k}: <pl> missing")
            # leftover Japanese (ignore U+3000)
            leftover = JP.findall(ev)
            if leftover:
                warnings.append(f"{src.name}:{k}: leftover JP chars {''.join(leftover[:12])!r}")
            # line width (visible chars, strip tags)
            for ln in ev.split("\n"):
                vis = TAG.sub("", ln)
                vis = vis.replace("\u3000", "  ")
                if len(vis) > 30:
                    warnings.append(f"{src.name}:{k}: long line ({len(vis)}): {vis[:40]!r}")

    print(f"Translated entries: {done}/{total}")
    print(f"PROBLEMS: {len(problems)}")
    for p in problems[:80]:
        print("  " + p)
    print(f"WARNINGS: {len(warnings)}")
    for w in warnings[:60]:
        print("  " + w)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
