# Kousoku Card Battle: Card Hero — English Translation Patch

A fan English translation of the Nintendo DS game
**Kousoku Card Battle: Card Hero (Japan)** (高速カードバトル カードヒーロー).

This repository contains the tooling, translated text and built patch artifacts.
The original Japanese ROM is kept untouched.

## Current status

- **Text translation:** complete — `3933 / 3933` entries, validator `PROBLEMS: 0`.
- **Built ROM:** `Card Hero (English).nds` (64 MiB, both `Msg/jp` and `Msg/kn` patched).
- **BPS patch:** `Card Hero (English).bps` (round-trip verified).
- **Boot smoke test:** boots in DeSmuME; title, main menu, name entry, reading-mode help, and save dialogs are in English.
- **Open quality task:** long-line reflow in story/UI boxes. See `docs/AUDIT_REPORT.md` for counts and the priority list, and `docs/PLAYTEST_CHECKLIST.md` for the manual QA checklist.

See [`HANDOFF.md`](HANDOFF.md) for the full handoff notes, commands, and source quirks.

## What is translated

All of the game's message text, which lives in the ROM's `Msg/jp` (and `Msg/kn`)
banks as Shift-JIS key/value files:

- Story / scenario dialogue (Speed, Junior, Senior, Pro chapters and sub-scenarios)
- menus, battle prompts, system / save / options messages
- card names, card help, card flavor text and tooltips
- NPC dialogue and profiles, in-game mail, tournament and shop dialogue
- Wi-Fi / wireless strings

Both the "kanji" and "hiragana" reading modes are patched to show English.

## Known limitations

- **Baked-in graphics text** (title logo, some button/label sprites, the name
  entry keyboard, and date labels `月` / `日`) is stored as tile graphics rather
  than message text and remains Japanese.
- The name-entry keyboard still uses kana; you can keep the default name.
- Many translated lines are longer than the actual text boxes and still need a
  layout/reflow pass (see `docs/AUDIT_REPORT.md`). `validate.py` only warns on
  lines over ~30 visible characters, so a clean `PROBLEMS: 0` is not a full
  layout guarantee.
- Wireless / Wi-Fi network flows and a full story playthrough have not been
  manually verified.

## Requirements

- Python 3.10+
- `ndspy` (`pip install ndspy`)
- Your own dump of the Japanese ROM, named
  `Kousoku Card Battle - Card Hero (Japan).nds` in this folder.

## Build the patched ROM

```powershell
python tools/build_rom.py --out "Card Hero (English).nds"
```

This reads `translations/en/*.txt`, falls back to the original text for any
untranslated key (currently none except the 70 empty `card_info_XXX` source
files), patches `Msg/jp` and `Msg/kn`, and writes a 64 MiB ROM padded with `0xFF`.

## Make a BPS patch (for distribution)

```powershell
python tools/make_bps.py "Kousoku Card Battle - Card Hero (Japan).nds" "Card Hero (English).nds" "Card Hero (English).bps"
```

Apply the `.bps` to your original ROM with any BPS patcher (e.g. Floating IPS /
beat / RomPatcher.js).

## Validate translations

```powershell
python tools/validate.py
```

Checks that keys, control tags and printf placeholders are preserved and flags
leftover Japanese or over-long lines. `<k>`, `<p>`, and `<pl>` are treated as
soft tags; all other `<...>` tags must match the source sequence exactly.

## Repository layout

- `tools/` — extraction, build, validation, card-text generators and BPS patch scripts
- `source/jp/` — extracted Japanese source text (`=== key` blocks)
- `translations/en/` — English translations (`=== key` blocks)
- `translations/STYLE.md`, `translations/GLOSSARY.md` — translation rules and names
- `docs/` — audit report and playtest checklist
- `extracted/rom/` — raw files pulled from the ROM (message banks, scripts, etc.)
- `work/` — scratch / inventory / test artifacts and emulator helpers
- `HANDOFF.md` — project handoff summary
