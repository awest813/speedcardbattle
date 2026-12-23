# Kousoku Card Battle: Card Hero — English Translation Patch

A fan English translation of the Nintendo DS game
**Kousoku Card Battle: Card Hero (Japan)** (高速カードバトル カードヒーロー).

This repository contains the tooling, translated text and built patch artifacts.
The original Japanese ROM is kept untouched.

## Current status

- **Text translation:** **100% complete** — `3,933 / 3,933` entries (`Msg/jp` and `Msg/kn`), validator `PROBLEMS: 0`, `WARNINGS: 4` (only the 4 preserved `<f3d_tｌ>` engine tag typos; 0 long-line warnings).
- **Dialogue layout & spacing:** Full ROM-wide reflow (`≤ 16` cells/line, `≤ 2` lines/page), fullwidth word-spacing fix for `LD937721.DAT`, and `NameTbl_*` ≤ 8-byte nameplate softlock fix (`STORY: 0 LONG, 0 TALL`; `NPC: 0 LONG, 0 TALL`).
- **Graphics (Phase 1 & 2 — 32 graphic archives patched):**
  - Spotless English **SPEED CARD BATTLE: CARD HERO** title screen (`TITLE.z`, restored clean background behind logo, verified live in DeSmuME).
  - 4 English battle banners (`FIRST TURN`, `2ND TURN`, `SUCCESS!`, `FAILED!`).
  - All **24 English Chapter & Tournament Title Cards** (`BG/Chapter_1.z` .. `Chapter_10.z`, `Chapter_11_1.z` .. `Chapter_11_14.z`).
  - English Birthday screen labels (`BIRTHDAY.z`: `月`/`日` → `M`/`D`) and Chapter Clear banner (`Clear.z`: `手にいれたカード` → `CARDS OBTAINED`).
- **Emulator verification:** Cold-boot, New Game onboarding, Save Data creation, cold-boot Save Load, Main Menu, Options, and Chapter 1 Story verified live in DeSmuME.
- **Hardware & emulator compatibility:** Validated NDS header/logo/banner CRCs, untouched `ARM9`/`ARM7`/overlays, 512-byte FAT sector alignment (`4,403` entries, `0` unaligned), `SWI 0x12` VRAM-safe LZ10 (`0` `disp==1` refs across all 31 `.z` archives, `+0` byte decompressed delta), English DS Home Menu banner (`Speed Card Battle: Card Hero`), and a strict BPS1 spec-compliant patch (~2.1 MB).
- **BPS patch:** `Card Hero (English).bps` — strict BPS1 round-trip verified against the untouched Japanese ROM (compatible with FLIPS, beat, RomPatcher.js, Delta, TWiLight Menu++).

### Checksums (SHA-256)

| File | Size (bytes) | SHA-256 |
|---|---:|---|
| `Kousoku Card Battle - Card Hero (Japan).nds` (required base ROM) | 67,108,864 | `72de7c4914418f940ba7e99b2c9b181e383671b95e1a1e1667b12e34b8f849f7` |
| `Card Hero (English).bps` | 2,156,163 | `022509ffc8166ddec22fe73c43b89ab43cddccd8b13d9324447a27fb3d1509ab` |
| `Card Hero (English).nds` (patched output) | 67,108,864 | `677ba7c1492991b6e282034951607199a3052fd7f365a8055ee5ed961f9c8b76` |

### How to apply the patch

1. Obtain your own clean dump of `Kousoku Card Battle - Card Hero (Japan).nds` matching the SHA-256 above.
2. Open any BPS patcher (e.g. **Floating IPS / FLIPS**, **beat**, or **RomPatcher.js**).
3. Select `Card Hero (English).bps` as the patch and your Japanese `.nds` as the base ROM, then save the patched `.nds`.

See [`HANDOFF.md`](HANDOFF.md) and [`docs/AUDIT_REPORT.md`](docs/AUDIT_REPORT.md) for full details.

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

- **Secondary baked-in graphics** (the name-entry kana keyboard, story bottom-screen watermark, and some secondary UI/pack labels) remain Japanese. You can keep the default player name (`Satoru`) during name entry.
- Wireless / Wi-Fi network flows and a full end-to-end story playthrough have not been manually verified (Chapter 1 and title/menu/save flows were spot-checked in DeSmuME).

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
