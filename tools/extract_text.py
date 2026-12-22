#!/usr/bin/env python3
"""Dump every Msg/jp message file into editable === key blocks."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
JP = ROOT / "extracted" / "rom" / "Msg" / "jp"
OUT = ROOT / "source" / "jp"
OUT.mkdir(parents=True, exist_ok=True)


def parse(data: bytes):
    pairs = []
    i = 0
    while i < len(data):
        j = data.find(b"\0", i)
        if j < 0:
            j = len(data)
        kb = data[i:j]
        if kb == b"":
            break
        key = kb.decode("ascii", "replace")
        i = j + 1
        j = data.find(b"\0", i)
        if j < 0:
            j = len(data)
        text = data[i:j].decode("cp932", "replace")
        i = j + 1
        pairs.append((key, text))
    return pairs


inventory = {}
for path in sorted(JP.glob("*.txt")):
    pairs = parse(path.read_bytes())
    chars = sum(len(re.sub(r"<[^>]*>", "", t)) for _, t in pairs)
    inventory[path.stem] = {"entries": len(pairs), "chars": chars}
    lines = [f"# {path.name}: {len(pairs)} entries, {chars} Japanese chars", ""]
    for key, text in pairs:
        lines.append(f"=== {key}")
        lines.append(text)
        lines.append("")
    (OUT / path.name).write_text("\n".join(lines), encoding="utf-8")

(ROOT / "work" / "inventory.json").write_text(
    json.dumps(inventory, ensure_ascii=False, indent=2), encoding="utf-8"
)
print("files", len(inventory), "entries", sum(v["entries"] for v in inventory.values()),
      "chars", sum(v["chars"] for v in inventory.values()))
