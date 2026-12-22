# Handoff — Card Hero English Translation Patch

Last updated: 2026-12-22

## TL;DR

The English text translation is **complete** and the patch builds cleanly:

- `translations/en/` covers **3,933 / 3,933** text entries (`PROBLEMS: 0`).
- `Card Hero (English).nds` and `Card Hero (English).bps` are built and verified.
- The game boots in DeSmuME and key UI flows were spot-checked.
- **Full-game dialogue polish complete:** `3,933/3,933` entries, `PROBLEMS: 0`, `WARNINGS: 4` (only the 4 preserved `<f3d_tｌ>` engine tag typos — 0 long-line warnings across the entire ROM), `NameTbl > 8B: 0`, **`STORY (spd/jr/sr/pro/sub/tournament): 0 LONG, 0 TALL`**, **`NPC (41 ctr_<char> files): 0 LONG, 0 TALL`**, `TRAILING: 0`, and `CD_SPACE: 0`. Fixed a critical game-breaking nameplate softlock in `global.txt` (`NameTbl_*` > 8 bytes, including `Announcer` and `Shop Owner`, froze the renderer before opening dialogue). Full story/network playtesting is still pending. See `docs/AUDIT_REPORT.md` and `docs/PLAYTEST_CHECKLIST.md`.

## Deliverables

| File | Size (bytes) | SHA-256 |
|---|---:|---|
| `Kousoku Card Battle - Card Hero (Japan).nds` (original, untouched) | 67,108,864 | `72de7c4914418f940ba7e99b2c9b181e383671b95e1a1e1667b12e34b8f849f7` |
| `Card Hero (English).nds` | 67,108,864 | `4c4a4fa97c473d608e2282006f4640c0558694a82502a98c764c3d395f331c9d` |
| `Card Hero (English).bps` | 60,024,845 | `dc1f1630582e4a3198dc33efb2e8a4be0db7320d91e58cde1af95606ac658575` |

The `.bps` was round-trip verified by `tools/make_bps.py`.

## Verification status

- `python tools/validate.py` → `Translated entries: 3933/3933`, `PROBLEMS: 0`, `WARNINGS: 4` (only the 4 preserved fullwidth `ｌ` engine tag typos; zero missing keys, tag mismatches, placeholder mismatches, leftover visible Japanese, or long-line warnings).
- `python tools/build_rom.py --out "Card Hero (English).nds"` → built 67,108,864 bytes, changed 690 message files, patched 32 graphic archives.
- `python tools/make_bps.py ...` → round-trip verified.
- All translation text is CP932-encodable.
- DeSmuME live verification after the latest build (see `work/saveload_test/` & `work/emu_audit/`):

  - Spotless English **SPEED CARD BATTLE: CARD HERO** title screen, fresh Save Data creation, Name Entry, Birthday (`M`/`D`), Reading Mode, Final Confirm, and cold-boot Save Load into Main Menu (`0p`, `What should I do?`, `Story`, `Options`) verified end-to-end.
  - Options screen (`My Data`, `Deck Inbox`, `Edit Name`, `Settings`) and Chapter 1 opening (`Reporter` TV cutscene, Mom, and English Chapter 1 Title Card) verified live with zero clipping or overflow.

## Commands

```powershell
# Validate all text against source/jp
python tools/validate.py

# Build the final ROM (patches Msg/jp and Msg/kn, pads to 64 MiB)
python tools/build_rom.py --out "Card Hero (English).nds"

# Build a verified BPS patch
python tools/make_bps.py "Kousoku Card Battle - Card Hero (Japan).nds" "Card Hero (English).nds" "Card Hero (English).bps"

# Quick emulator harness (DeSmuME path is hard-coded in work/launch_emu.py)
python work/launch_emu.py "Card Hero (English).nds"
python work/emu_ctl.py shot my_screenshot.png
python work/emu_ctl.py key start 1.0
python work/emu_ctl.py click 190 810 0.5
```

Screenshots are written into `work/`; pass a bare filename, not `work/...`.

## Project layout

| Path | Purpose |
|---|---|
| `tools/extract_text.py` | Dumps raw `Msg/jp` files into editable `source/jp/*.txt` blocks. |
| `tools/build_rom.py` | Parses `translations/en/*.txt`, patches both `Msg/jp` and `Msg/kn`, pads ROM to 64 MiB. |
| `tools/validate.py` | Checks keys/order, hard tag sequence, placeholders, `<pl>`, and reports leftover JP / long lines. |
| `tools/make_bps.py` | Creates and round-trip verifies `.bps` patches. |
| `tools/gen_cards_a..d.py` | Card flavor-text generators used for `card_info_XXX.txt`. |
| `source/jp/` | 418 extracted source files (`=== key` blocks). |
| `translations/en/` | 348 translated files; 70 empty `card_info_XXX` source files have no translation file and need none. |
| `translations/STYLE.md` | Translation conventions and the corrected text-box width guidance. |
| `translations/GLOSSARY.md` | Character/place/card-name glossary. |
| `work/` | Inventory, batches, test ROM, screenshots, emulator helpers. |
| `docs/AUDIT_REPORT.md` | Detailed audit findings, fixes and remaining risks. |
| `docs/PLAYTEST_CHECKLIST.md` | Prioritized manual test checklist for the next pass. |

## What is translated

All message-bank text in `Msg/jp` and `Msg/kn`:

- All story/scenario chapters (Speed, Junior, Senior, Pro) and sub-scenarios.
- UI/system/save/options/menu strings, mail messages, tutorials, shop prompts.
- Card names, card help, card flavor text, result screens, deck names, designations.
- NPC greetings/battle/trade dialogue and profiles (`ctr_*`), including `ctr_info` profiles.
- Wireless / Wi-Fi strings.

Both reading modes are patched so the game shows English regardless of the kanji/hiragana setting.

## What remains / next priorities

1. **Full playtest of key flows** using `docs/PLAYTEST_CHECKLIST.md`: new-game name entry, save/suspend dialogs, main-menu internal monologue, story scenes, NPC hub dialogue, battle prompts, shop text, mail viewer, tournaments, and both reading modes. Spot-fix any remaining visual/pacing tweaks found during playtesting.
2. **Optional graphics pass.** Baked tile graphics (title logo, some button/label sprites, name-entry kana keyboard, Japanese date labels `月` / `日`) remain Japanese. This is documented in `README.md`.
3. **Network / wireless testing** is still unverified (local Wireless, Wi-Fi, friend/trade flows).

## Important source quirks (do not “fix” accidentally)

The validator requires exact hard-tag order and spelling. The source contains several odd tags that were preserved deliberately:

- Fullwidth `ｌ` in tags such as `<f3d_tｌ 2>` and `<f3d_tｌ 0>` (multiple scenes / `ctr_erika`, `ctr_kisaragi`, `spd_scene1_5`).
- `<f3d_Wa>` with capital `W`, `<f3d_tl>` with no argument, `<f3d_tl 2.` with a trailing period, `<f3d_ro 0><f3d_ro 0>` repeated.
- `<f3d_ro>` / `<f3d_2 -2>` / `<f3d_3 -2>` style non-standard position tags in some `ctr_*` files.
- `<f3d_wa>` / `<f3d_Wa>` and speaker name-plate tags (`<f satoru_n>`, `<f_nm ...>`) are engine tags, not visible text; keep them verbatim.
- `Msg/us` is incomplete and was **not** used as a base; the patch builds from the `jp`/`kn` banks.
- 70 `card_info_XXX` source files are empty and have no `translations/en` counterpart; `build_rom.py` falls back to the original (empty) text.

## Build / encoding gotchas

- All output text is encoded as CP932. Do not introduce Unicode characters outside CP932 (for example, U+2014 em dash fails to encode; use ASCII `--` or rephrase).
- Validator soft tags are only `<k>`, `<p>`, `<pl>`; every other `<...>` tag must match the source sequence exactly.
- `build_rom.py` converts literal `\n` escapes in translation files to newlines. Literal line breaks in the `.txt` files are also newlines in the ROM.
- Line breaks inside text are real 0x0A characters; do not add trailing spaces or tabs to text lines.
- `work/` contains stale artifacts from earlier testing (`shot_*.png`, `test_en.nds`); use the root `Card Hero (English).nds` as the canonical build.
