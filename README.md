# Speed Card Battle: Card Hero — English Translation Patch

[![Translation](https://img.shields.io/badge/translation-100%25%20(3%2C933%20entries)-brightgreen)](docs/AUDIT_REPORT.md)
[![Graphics](https://img.shields.io/badge/graphics-32%20archives%20patched-blue)](assets/en/)
[![Platform](https://img.shields.io/badge/platform-Nintendo%20DS-red)](#hardware--emulator-compatibility)
[![Release](https://img.shields.io/badge/release-v1.0.0-orange)](https://github.com/awest813/speedcardbattle/releases/latest)

A complete fan English translation patch and open-source build pipeline for the Nintendo DS game **Kousoku Card Battle: Card Hero (Japan)** (高速カードバトル カードヒーロー).

> **Download the latest patch:** Grab `Card_Hero_English_Patch.zip` (603 KB) from the [**Releases page**](https://github.com/awest813/speedcardbattle/releases/latest). No copyrighted ROM files are hosted or distributed in this repository.

---

## Highlights

- **100% English Text (`3,933 / 3,933` entries):**
  - Complete story dialogue (Speed, Junior, Senior, and Pro arcs plus all sub-scenarios and tournaments)
  - All 165 card names, 172 ability/effect descriptions, and 327 card flavor/alias entries
  - Menus, battle prompts, deck editor, Maruhige Shop, Blend-kun, Mail, Options, Save/Suspend dialogs, NPC hub profiles, and Wireless/Wi-Fi strings
  - Both in-game reading modes (**Kanji** `Msg/jp` and **Hiragana** `Msg/kn`) are patched to display English
- **English Graphics (32 NITRO 2D Archives + DS Home Banner):**
  - Restored English **SPEED CARD BATTLE: CARD HERO** title screen (`TITLE.z`)
  - 4 English pixel-art battle banners (`FIRST TURN`, `2ND TURN`, `SUCCESS!`, `FAILED!`)
  - All **24** English Chapter & Tournament Title Cards (`BG/Chapter_1.z` – `Chapter_10.z`, `Chapter_11_1.z` – `Chapter_11_14.z`)
  - English Birthday labels (`BIRTHDAY.z`: `月`/`日` → `M`/`D`) and Chapter Clear banner (`Clear.z`: `CARDS OBTAINED`)
  - English DS / DSi / 3DS Home Menu banner (`Speed Card Battle: Card Hero`) with valid Banner CRC16
- **Layout, Font & Softlock Fixes:**
  - Full ROM-wide dialogue reflow (`≤ 16` cells/line, `≤ 2` lines/page; `STORY: 0 LONG, 0 TALL`; `NPC: 0 LONG, 0 TALL`)
  - Automatic fullwidth word-spacing transform for the game's 2-byte Shift-JIS bitmap font (`LD937721.DAT`)
  - Fixed a renderer softlock caused by speaker nameplates (`NameTbl_*`) exceeding 8 Shift-JIS bytes
  - Live-verified in **DeSmuME** across Title, New Game onboarding, Save/Load, Options, My Data, Settings, Story Select, and Chapter 1

---

## How to Apply the Patch

1. Dump your own clean copy of **`Kousoku Card Battle - Card Hero (Japan).nds`** matching the base ROM SHA-256 checksum below.
2. Download and extract **`Card_Hero_English_Patch.zip`** from [**Releases**](https://github.com/awest813/speedcardbattle/releases/latest).
3. Apply **`Card Hero (English).bps`** to your Japanese `.nds` using any standard BPS patcher:
   - **Web / Mobile:** [RomPatcher.js](https://www.marcrobledo.com/RomPatcher.js/)
   - **Windows / Linux / macOS:** [Floating IPS (FLIPS)](https://github.com/Alcaro/Flips) or **beat**
4. Save the patched output as `Card Hero (English).nds` and play!

### Checksums (SHA-256)

| File | Size (bytes) | SHA-256 |
|---|---:|---|
| `Kousoku Card Battle - Card Hero (Japan).nds` *(required base ROM)* | 67,108,864 | `72de7c4914418f940ba7e99b2c9b181e383671b95e1a1e1667b12e34b8f849f7` |
| `Card Hero (English).bps` *(strict BPS1 patch)* | 2,156,210 | `a30cc0cf5f95d58af31fabe27c70306e16146e16a2f8da8c18d47c255c358b74` |
| `Card Hero (English).nds` *(patched output)* | 67,108,864 | `edbedf90aa6cc92b49dc65680ad07d34b0a37ceb5d5c65f049c641877dc9b665` |
| `Card_Hero_English_Patch.zip` *(release archive)* | 618,019 | `44d181db92efb1980664811696dc5ad263a3cc838a85ed4632ebf91b332b14ab` |

---

## Hardware & Emulator Compatibility

The patched ROM is audited for real Nintendo DS / DSi / 3DS hardware (flashcarts & **TWiLight Menu++ / `nds-bootstrap`**) as well as **DeSmuME**, **melonDS**, **Delta**, and **DraStic**:

| Check | Status | Details |
|---|---|---|
| **NDS Header, Logo & Banner CRCs** | Pass | `HeaderCRC = 0x7007`, `LogoCRC = 0xCF56`, `BannerCRC = 0xED83` |
| **ARM9 / ARM7 / Overlays** | Pass | 100% byte-identical to retail (no AP or flashcart breakage) |
| **Save Chip Auto-Detection** | Pass | Game code `YCHJ` and `0x09` (64 MiB) capacity preserved; `5.92 MiB` clean `0xFF` tail |
| **FAT Sector Alignment** | Pass | All `4,403` entries are 512-byte (`0x200`) aligned (`0` unaligned) |
| **VRAM / `SWI 0x12` LZ10 Safety** | Pass | All 31 `.z` archives have `+0` decompressed delta and `0` `disp==1` back-references |
| **BPS1 Spec Compliance** | Pass | Strict BPS1 (`SourceRead` + relocated `SourceCopy`), round-trip verified |

---

## Known Limitations

- **Secondary baked-in graphics:** The on-screen name-entry kana keyboard (which already includes an `A/1` Latin letter tab), the faded story bottom-screen watermark, and some minor UI/pack art remain Japanese. You can also keep the default player name (`Satoru`).
- **Playtest coverage:** Title, onboarding, save/load, Options/My Data/Settings, and Chapter 1 were verified live in DeSmuME. Later chapters (2–10), tournaments, and Wireless/Wi-Fi flows have passed full static validation (`PROBLEMS: 0`) but have not yet been manually played end-to-end.

---

## Building from Source

### Requirements
- Python 3.10+
- `ndspy` and `Pillow` (`pip install ndspy pillow`)
- Your own clean dump of `Kousoku Card Battle - Card Hero (Japan).nds` placed in the repository root

### Commands

```powershell
# 1. Validate all 3,933 translations against source/jp
python tools/validate.py

# 2. Build the patched 64 MiB ROM (patches Msg/jp, Msg/kn, 32 graphics archives, and DS banner)
python tools/build_rom.py --out "Card Hero (English).nds"

# 3. Generate and round-trip verify the strict BPS1 patch (~2.1 MB)
python tools/make_bps.py "Kousoku Card Battle - Card Hero (Japan).nds" "Card Hero (English).nds" "Card Hero (English).bps"
```

---

## Repository Layout

| Path | Description |
|---|---|
| [`tools/`](tools/) | Build, validation, graphics patching (`patch_gfx.py`), banner/chapter generators, and strict BPS1 patcher (`make_bps.py`) |
| [`source/jp/`](source/jp/) | Extracted Japanese source text (`=== key` blocks) |
| [`translations/en/`](translations/en/) | 348 translated English message files (`3,933 / 3,933` entries) |
| [`assets/en/`](assets/en/) | English title artwork, battle banners, and 24 chapter/tournament title cards |
| [`translations/STYLE.md`](translations/STYLE.md) | Translation style guide and DS text-box width rules |
| [`translations/GLOSSARY.md`](translations/GLOSSARY.md) | Character, place, and card terminology glossary |
| [`docs/AUDIT_REPORT.md`](docs/AUDIT_REPORT.md) | Full audit log covering text, cards, graphics, emulator tests, and DS hardware checks |
| [`docs/PLAYTEST_CHECKLIST.md`](docs/PLAYTEST_CHECKLIST.md) | Manual playtest checklist for full-game playthroughs |
| [`HANDOFF.md`](HANDOFF.md) | Technical handoff summary and build gotchas |

---

## Credits & Influences

- [**Trade & Battle: Card Hero (GBC) English Translation**](https://github.com/GrouchoGlasses42/card-hero-gbc) by **GrouchoGlasses42** — credited as a key influence on recurring card names, puns, and series terminology alignment (`Octokay`, `Bombo`/`Bombert`, `Jarres`/`Jarrett`, `Walther`, `Beyoing`, `Level Swap`, `Berserk`, `Bobokov`, `Mamashroom`, `Lost Stone`, and more).

---

## Disclaimer

This project is an unofficial, non-commercial fan translation. All game rights belong to **Nintendo** and **Intelligent Systems**. This repository contains only original translation text, custom English artwork, and build scripts — no copyrighted ROM data is included.
