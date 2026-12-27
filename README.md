# Speed Card Battle: Card Hero — English Translation Patch

[![Release](https://img.shields.io/badge/release-v1.0.5-orange)](https://github.com/awest813/speedcardbattle/releases/latest)
[![Translation](https://img.shields.io/badge/translation-100%25%20(3%2C933%20entries)-brightgreen)](docs/AUDIT_REPORT.md)
[![Graphics](https://img.shields.io/badge/graphics-32%20archives%20%2B%20DS%20banner-blue)](assets/en/)
[![Patch](https://img.shields.io/badge/patch-BPS1%20(2.1%20MB)-informational)](https://github.com/awest813/speedcardbattle/releases/latest)
[![Platform](https://img.shields.io/badge/platform-Nintendo%20DS-red)](#hardware--emulator-compatibility)

A complete fan English translation patch, custom English graphics pipeline, and open-source build toolkit for the Nintendo DS game **Kousoku Card Battle: Card Hero (Japan)** (高速カードバトル カードヒーロー).

> **Download:** Get `Card_Hero_English_Patch.zip` (~605 KB) from the [**Latest Release**](https://github.com/awest813/speedcardbattle/releases/latest).
> No copyrighted ROMs are hosted or distributed in this repository.

---

## Quick Start — How to Apply

1. Dump your own clean copy of **`Kousoku Card Battle - Card Hero (Japan).nds`** matching the base ROM SHA-256 below.
2. Download and extract **`Card_Hero_English_Patch.zip`** from [**Releases**](https://github.com/awest813/speedcardbattle/releases/latest).
3. Apply **`Card Hero (English).bps`** to your Japanese `.nds` using any standard BPS patcher:
   - **Web / Mobile:** [RomPatcher.js](https://www.marcrobledo.com/RomPatcher.js/)
   - **Desktop (Windows / Linux / macOS):** [Floating IPS (FLIPS)](https://github.com/Alcaro/Flips) or **beat**
4. Save the output as `Card Hero (English).nds` and play on real hardware or your preferred DS emulator.

### Checksums (SHA-256 — `v1.0.5`)

| File | Size (bytes) | SHA-256 |
|---|---:|---|
| `Kousoku Card Battle - Card Hero (Japan).nds` *(required base ROM)* | 67,108,864 | `72de7c4914418f940ba7e99b2c9b181e383671b95e1a1e1667b12e34b8f849f7` |
| `Card Hero (English).bps` *(strict BPS1 patch)* | 2,143,701 | `b82139e256cdfc59f7be6c428ff803051cb0e1ea5ddf26fe3a18c19c2531d846` |
| `Card Hero (English).nds` *(patched output)* | 67,108,864 | `d6998fd6b4edc773e3ab1fe136c3c17571e045aae95908e2c50ea0bdbd25fb02` |
| `Card_Hero_English_Patch.zip` *(release archive)* | 605,607 | `5ae3afee061b5d5513198ca7e10cf5bda04ba25e574a078f8b460d450ca33f82` |

---

## What's Included

### 100% English Script & UI (`3,933 / 3,933` entries)
- **All 10 Story Chapters & 4 Rule Styles:** Speed Battle (Ch. 1–5), Junior Rule (Ch. 6–8), Senior Rule (Ch. 9), and Pro Rule (Ch. 10), plus all 6 sub-scenarios and 14 Kurama Club tournaments.
- **All 165 Cards & Card Inspector:** Every card name, monster skill, attack range, ability tooltip, Analysis note, and flavor description — aligned with the GBC *Card Hero* series terminology and fitted to the DS Card Inspector's 11-character column.
- **Full System & Hub Localization:** Main Menu, Deck Editor, Maruhige Shop, Blend-kun, Collection, Mail, Options / My Data / Settings, Save / Suspend dialogs, post-battle results, 41 Center Mall NPCs, and Wireless / Wi-Fi strings.
- **Both Reading Modes Patched:** Both **Kanji** (`Msg/jp`) and **Hiragana** (`Msg/kn`) banks are translated with 100% parity so English renders identically regardless of the in-game reading setting.

### English Graphics (32 NITRO 2D Archives + DS Home Banner)
- **Title Screen (`TITLE.z`):** Cleanly restored background artwork with custom English **SPEED CARD BATTLE: CARD HERO** logo and original pixel-sharp copyright strip.
- **Battle Banners (`BGFx/*.z`):** Custom pixel-art **`FIRST TURN`**, **`2ND TURN`**, **`SUCCESS!`**, and **`FAILED!`** banners (the remaining battle banners are already English in the Japanese ROM).
- **All 24 Chapter & Tournament Title Cards (`BG/Chapter_1..10.z`, `Chapter_11_1..14.z`):** Color-coded by arc (Speed orange, Junior green, Senior blue, Pro crimson).
- **UI Graphics & Home Banner:** Birthday screen labels (`BIRTHDAY.z`: `月`/`日` → `M`/`D`), Chapter Clear banner (`Clear.z`: `CARDS OBTAINED`), and English DS / DSi / 3DS Home Menu banner (`Speed Card Battle: Card Hero`).

### Engine, Font & Layout Engineering
- **Dialogue Reflow & Word Spacing:** Full ROM-wide reflow (`≤ 16` cells/line, `≤ 2` lines/page; `STORY+NPC LONG = 0`) with automatic ASCII-to-fullwidth space conversion (`0x20` → `U+3000`) for the game's Shift-JIS bitmap font (`LD937721.DAT`), plus 100% verified glyph coverage (`0` missing glyphs).
- **Nameplate Softlock Fix:** Enforced the engine's strict 8-byte Shift-JIS limit across all `NameTbl_*` entries (`0` over-limit entries).
- **Live UI & Battle Fixes:** Fixed My Data designation overlap (all 61 titles ≤ 8 chars), Options/Settings button labels, Card Inspector 11-char column wrapping across all 165 cards, battle skill/result widths, and all 7 color-coded in-battle tutorial overlays.

---

## Hardware & Emulator Compatibility

Audited for real **Nintendo DS / DSi / 3DS** hardware (flashcarts & **TWiLight Menu++ / `nds-bootstrap`**) as well as **DeSmuME**, **melonDS**, **Delta**, and **DraStic**:

| Check | Status | Verified Details |
|---|---|---|
| **NDS Header, Logo & Banner CRCs** | Pass | All CRCs valid (`BannerCRC = 0xED83`), game code `YCHJ` & 64 MiB capacity preserved |
| **ARM9 / ARM7 / Overlays** | Pass | 100% byte-identical to retail (no AP, flashcart, or `nds-bootstrap` breakage) |
| **FAT Sector Alignment** | Pass | All `4,403` files are 512-byte (`0x200`) aligned (`0` unaligned) for smooth SD/DMA reads |
| **VRAM / `SWI 0x12` LZ10 Safety** | Pass | All 31 `.z` archives have `+0` decompressed delta, `0` `disp==1` refs, `0` directory mismatches |
| **Strict BPS1 Spec Compliance** | Pass | Sector-relocated `SourceCopy` (~2.1 MB patch), round-trip verified for FLIPS / RomPatcher.js / beat |

---

## Playtest Coverage & Known Limitations

- **Verified live in DeSmuME:** Title Screen, Fresh Save creation, Name / Birthday / Reading Mode onboarding, Cold-Boot Save Load, Main Menu, Options (`My Data`, `Deck Inbox`, `Edit Name`, `Settings` top & bottom), Story Select, Chapter 1 opening → English Title Card → classroom → Haruka CG → cafeteria → Kiriwo's entrance → Card Inspector (`Skills` tab) → live Speed Battle 1 (`[How to Place]` tutorial & hand/board UI).
- **Full-ROM static & binary verification:** All 418 ROM message files across Chapters 1–10 (Speed, Junior, Senior, Pro), sub-scenarios, tournaments, NPCs, shop, and cards pass `tools/validate.py` (`3,933 / 3,933`, `PROBLEMS: 0`) and `Msg/jp` ↔ `Msg/kn` binary parity (`0` errors).
- **Known limitations:**
  - Secondary baked-in graphics (the on-screen kana keyboard — which already includes an `A/1` Latin letter tab — the faded story bottom-screen watermark, and minor battle-board tiles like `前`/`後`/`ターンエンド`) remain Japanese by design.
  - Later chapters (Ch. 2–10), tournaments, and Wireless / Wi-Fi flows are fully verified statically and in-ROM, but have not yet been manually played end-to-end. See [`docs/PLAYTEST_CHECKLIST.md`](docs/PLAYTEST_CHECKLIST.md) to help report any issues!

---

## Building from Source

### Requirements
- Python 3.10+
- `ndspy` and `Pillow` (`pip install ndspy pillow`)
- Your own clean dump of `Kousoku Card Battle - Card Hero (Japan).nds` in the repository root

### Commands

```powershell
# 1. Validate all 3,933 translations against source/jp
python tools/validate.py

# 2. Build the patched 64 MiB ROM (Msg/jp, Msg/kn, 32 graphics archives, English DS banner)
python tools/build_rom.py --out "Card Hero (English).nds"

# 3. Generate and round-trip verify the strict BPS1 patch (~2.1 MB)
python tools/make_bps.py "Kousoku Card Battle - Card Hero (Japan).nds" "Card Hero (English).nds" "Card Hero (English).bps"
```

---

## Repository Layout

| Path | Description |
|---|---|
| [`tools/`](tools/) | ROM builder (`build_rom.py`), validator (`validate.py`), graphics patcher (`patch_gfx.py`), banner/chapter generators, and strict BPS1 encoder (`make_bps.py`) |
| [`translations/en/`](translations/en/) | 348 translated English message files (`3,933 / 3,933` entries) |
| [`source/jp/`](source/jp/) | Extracted Japanese source text (`=== key` blocks) |
| [`assets/en/`](assets/en/) | Custom English title art, 4 battle banners, and 24 chapter/tournament title cards |
| [`translations/STYLE.md`](translations/STYLE.md) | Translation conventions and DS text-box width rules |
| [`translations/GLOSSARY.md`](translations/GLOSSARY.md) | Character, place, and card terminology glossary |
| [`docs/AUDIT_REPORT.md`](docs/AUDIT_REPORT.md) | Full engineering & audit log (text, cards, graphics, emulator playtests, DS hardware) |
| [`docs/PLAYTEST_CHECKLIST.md`](docs/PLAYTEST_CHECKLIST.md) | Manual playtest checklist for full-game playthroughs |
| [`HANDOFF.md`](HANDOFF.md) | Technical handoff summary and build gotchas |

---

## Credits & Influences

- [**Trade & Battle: Card Hero (GBC) English Translation**](https://github.com/GrouchoGlasses42/card-hero-gbc) by **GrouchoGlasses42** — credited as a key influence on recurring card names, puns, and series terminology alignment (`Octokay`, `Bombo`/`Bombert`, `Jarres`/`Jarrett`, `Walther`, `Beyoing`, `Level Swap`, `Berserk`, `Bobokov`, `Mamashroom`, `Lost Stone`, and more).

---

## Disclaimer

This project is an unofficial, non-commercial fan translation. All game rights belong to **Nintendo** and **Intelligent Systems**. This repository contains only original translation text, custom English artwork, and build scripts — no copyrighted ROM data is included.
