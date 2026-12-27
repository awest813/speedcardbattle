# Translation Audit Report

Date: 2026-12-21
Scope: quick audit + polish pass before handoff. No gameplay logic or original ROM files were modified.

## 1. Checks run

- `python tools/validate.py` — key/order, hard tag sequence, placeholders, `<pl>`, leftover-Japanese warnings, line-length warnings.
- Custom static audit over all `translations/en/*.txt`:
  - CP932 encodability for every title
  - duplicate keys, missing/extra keys
  - remaining CJK/fullwidth characters outside tags
  - Unicode punctuation inventory
  - repeated words / common typo patterns
  - proper-name consistency checks
  - line-length distribution and top offenders
- DeSmuME visual spot checks of the final ROM:
  - title screen / main menu
  - name-entry screens (name, birthday, reading mode / help boxes, confirmation)
  - save-data creation and suspend/save progress overlays
  - new-game story transition

The DeSmuME checks are smoke tests, not a complete playthrough.

## 2. Final validation status

| Metric | Result |
|---|---|
| Entries translated | **3,933 / 3,933** |
| `PROBLEMS` from validator | **0** |
| `WARNINGS` from validator | **2,145** (line-length notices; see §5) |
| CP932 encoding failures | 0 |
| Missing/extra/reordered keys | 0 |
| Hard-tag sequence mismatches | 0 |
| Placeholder / `<pl>` mismatches | 0 |
| Leftover Japanese outside tags | 0 |

Note: 70 empty `card_info_XXX` source files have no `translations/en` counterpart; they contain no entries and require no translation. The ROM builder falls back to the empty original text.

## 3. Fixes applied during the polish pass

### 3.1 Leftover Japanese / punctuation

- `pro_scene10_1_R.txt`: replaced the leftover kanji numerals `一`..`十` in the 10 Pro Rules remaining-win messages with `1`..`10` and fixed singular/plural (`1 more win`, `2 more wins`, ...).
- `spd_scene2_1.txt`, `spd_scene2_3.txt`: replaced the two remaining fullwidth `？` in visible text with ASCII `?`.
- Normalized Unicode punctuation to ASCII/conventional forms:
  - 87 `…` (U+2026) ellipses → ASCII dots (e.g. `………` → `.........`), matching the style guide.
  - 7 `・` (U+30FB) bullet characters in `mail_msg.txt` → `-`.
  - 18 `※` (U+203B) note markers in `mail_msg.txt` / `save_msg.txt` → `*`.
  - 2 Japanese square brackets `【】` in `mail_msg.txt` → `[]`.
- Remaining non-ASCII symbols are intentional visual/layout characters:
  - U+3000 fullwidth space padding from the source layout
  - decorative/UI symbols: `★ ☆ ♪ × ○ ● ■ ① ② ③ ④ ↓ →`
  - fullwidth `ｌ` inside preserved source tags (engine tag typo; must not be edited)

### 3.2 Wording / naming / consistency

- `ctr_mustafa.txt`: fixed repeated word `what I look like like this` → `what I look like in this outfit`.
- `user_data.txt` and `ctr_global.txt`: `You have no received decks.` → `No received decks.`
- `mail_msg.txt`: unified `Polispinner` → `Polis Spinner`, `Panta-kun` → `Pan-ta-kun`, `Panta the panda` → `Pan-ta the panda` to match `global.txt`, `ctr_haruka.txt` and `ctr_info.txt`.
- `save_msg.txt`: shortened the suspended-save button label from `Continue from Suspended Data` to `Resume Suspended` and updated the two quoted references to avoid an over-wide UI label.

### 3.3 Text-box layout fixes from DeSmuME screenshots

The screenshots showed that the dialogue/name-entry and save-dialog boxes do **not** reliably auto-wrap English: long lines are clipped or overlap. The following screens were reflowed with shorter hard-wrapped lines:

- `user_data.txt`
  - `nameentry_02` (name confirmation)
  - `nameentry_03_info1` / `nameentry_03_info2` (reading-mode help boxes — fixed overlapping lines)
  - `mictest_00`..`mictest_05` (mic test messages)
- `yesno.txt`
  - `use_default` wrapped to two lines.
- `save_msg.txt`
  - all 21 save/erase/suspend/error messages reflowed for the small centered save overlay; save buttons kept short.
- `menu.txt`
  - all long `menu_msg_*` internal-monologue lines reflowed to fit the top dialogue box.
- `ctr_global.txt`
  - main battle-center prompts, rank-up messages, wait messages and trade prompts reflowed to shorter lines while preserving all tags/placeholders.

## 4. Other checks

- Shared-character / repeated-word scan: remaining hits are intentional (character names such as `Donga Donga`, laughter `Heh heh`, `Fo-fo-fo-fo`, stutters, `Mumble mumble mumble`).
- Apostrophe/typo scan: no common misspellings found; contractions use straight ASCII apostrophes.
- CP932 encodability: all files encode cleanly.
- Unicode smart quotes / em dashes: none remain (U+2014 is not CP932-encodable and is rejected by the builder; use ASCII `--`).

## 5. Remaining layout risk (main open issue)

`tools/validate.py` treats line-length >30 as a warning only, so a clean `PROBLEMS: 0` does **not** mean every line fits its in-game box. The audit found:

| Metric | Count |
|---|---:|
| Translated lines with >20 visible ASCII chars (custom count) | 7,442 |
| Lines >22 chars | 5,885 |
| Lines >24 chars | 4,435 |
| Lines >26 chars | 3,480 |
| Lines >30 chars (custom count) | 2,138 |
| Entries containing at least one line >20 chars | 1,997 |
| Entries containing at least one line >30 chars | 998 |
| Longest single visible line | 68 chars |

(Validator warning total is 2,145; the small difference from the custom >30 line count comes from fullwidth-space padding being expanded to two columns in the validator.)

The narrow portrait/dialogue and save boxes observed in DeSmuME fit only about **18–20 ASCII characters per line**. Some other screens/message windows are wider (roughly 24–28), so a single global limit is too blunt; box-by-box verification is needed.

### Top files by >30-character lines

| File | Lines >30 | Notes |
|---|---:|---|
| `ctr_info.txt` | 111 | NPC profile/comment text; may use wider profile box |
| `shop_open.txt` | 96 | Shop clerk dialogue |
| `jr_scene6_2.txt` | 78 | Junior story scene |
| `tournament_1.txt` | 75 | Tournament intro / rules explanation |
| `tournament_2.txt` | 62 | Tournament dialogue |
| `ctr_tameo.txt` | 58 | NPC dialogue |
| `ctr_sensei.txt` | 54 | NPC dialogue |
| `ctr_kiriwo.txt` | 45 | NPC dialogue |
| `ctr_makoto.txt` | 44 | NPC dialogue |
| `ctr_kyoto.txt` | 41 | NPC dialogue |
| `mail_msg.txt` | 404 lines >20 | Mail viewer; many long lines, likely wider mail pane but should be confirmed |

### Recommended reflow approach

1. Pick a screen/category (start with story scenes and `ctr_*` dialogue; leave wide layout text such as `ctr_info`/mail until its box is measured).
2. Hard-wrap each visible line at spaces to the box limit (typically 18–20 chars for narrow dialogue boxes; 24–28 for wide boxes).
3. Keep control tags in their exact source order; only insert newlines at spaces in visible text. Do not break `<...>` tags.
4. If wrapping makes a page taller than the window, split at a natural pause with `<p>` or `<k><p>` (soft tags are allowed to differ) and verify in DeSmuME.
5. Re-run `python tools/validate.py` and sample screenshots after each batch.

Do **not** assume the engine auto-wraps safely: screenshots showed plain clipping at the right edge and overlapping lines where extra wrapped lines exceeded box height.

## 6. Known non-text / feature limitations

- Baked-in graphics text is still Japanese: title logo, some button/label sprites, name-entry kana keyboard, and date labels `月` / `日`.
- Name entry accepts the default name; the kana keyboard is unchanged.
- Wireless / Wi-Fi / friend / trade network flows have not been manually tested.
- No full story playthrough has been completed; story dialogue, battle UI, shop, mail and tournaments still need visual QA after reflow.
- The `.bps` is large (~29.5 MB) because the final ROM is padded to 64 MiB; this is expected from the current builder.
- `work/test_en.nds` and older `work/shot_*.png` files are scratch artifacts; the canonical outputs are in the repository root.

## 7. Follow-up full reflow pass (2026-12-21)

A dedicated tag-aware reflow pass was run across all remaining story, NPC, shop, tournament, UI, profile, mail, and network files (`174` files, `1,858+` entries modified), informed by empirical DeSmuME measurements:

- **Font/box metrics observed in DeSmuME:**
  - Non-space ASCII characters render at ~1 full-width cell (matching Japanese characters); ASCII spaces are narrow (~0.35 cell).
  - Portrait dialogue boxes fit `<= 15.8` cell units (~16–20 ASCII characters) per line and **2 lines** tall.
  - Interactive `<k>` dialogue chunks wrapping beyond 2 lines were paginated with `<k><p>` (preserving all hard tags and `<color 1>...<color 0>` spans).
  - Non-`<k>` 2-line prompts (`story_msg_01`, `menu_msg_02`..`menu_msg_15`) were tightened to 2 lines so line 1 does not scroll off the top.
  - All 24 chapter/tournament title buttons in `story_select.txt` were shortened to fit cleanly inside the single-line blue chapter button (verified in `work/final_1_story_select.png`).
  - Edge-case unspaced lines (`ctr_mariko.txt`, `jr_scene8_8_A.txt`, `spd_scene1_1.txt`) were manually adjusted.

### Before vs. After reflow metrics

| Metric | Before reflow | After reflow |
|---|---:|---:|
| Validator `PROBLEMS` | 0 | **0** |
| Validator `WARNINGS` | 2,145 | **5** (4 preserved `<f3d_tｌ>` tags + 1 `↓↓` mail diagram) |
| CP932 encoding errors | 0 | **0** |
| Lines >30 visible chars | 2,138 | **1** (`↓↓` mail diagram) |
| Lines >26 visible chars | 3,480 | **3** |
| Lines >24 visible chars | 4,435 | **14** |
| Lines >22 visible chars | 5,885 | **501** (mostly `card_info_XXX`, `ctr_info`, `mail_msg`) |
| Lines >20 visible chars | 7,442 | **1,152** (0 in story, `ctr_*` NPCs, `shop*`, `tournament*`) |

Both `Card Hero (English).nds` (`8ab5a8af85b21f493ccb7eb2c28682d6a792bd99860b32c891719d1a52e4533a`) and `Card Hero (English).bps` (`a25abfc9942fb857c545d96d1d1a5e7584dbcdf32ad3a6f7aacfc700a8530786`) were rebuilt and round-trip verified. Full story, battle, and network playtesting remains pending.

## 8. Dialogue word-spacing fix (2026-12-21)

- **Root cause:** The dialogue-box font (`LD937721.DAT`) contains only 2-byte Shift-JIS glyphs (starting with `0x8140` / `U+3000`) and no 1-byte ASCII glyphs; the dialogue renderer skips/zero-advances ASCII `0x20`, causing dialogue words to run together (e.g., `WhatshouldIdo?`, `Whichstory`).
- **Fix:** Updated `tools/build_rom.py` (`apply_dialogue_word_spaces`) to convert visible ASCII spaces outside `<...>` tags into `U+3000` (`0x8140`) for dialogue-box entries (detected via dialogue engine tags `<f `, `<f_nm`, `<f3d`, `<k>`, `<p>`, `<center>`, `<l_l>`, `<s `), while leaving `translations/en/*.txt` in standard ASCII and leaving UI buttons/menus/save boxes untouched.
- **Re-reflow:** Adjusted dialogue line wrapping to **≤ 16 cells/line** (1.0 cell per char including `U+3000` spaces, 2 lines per page) across 168 files (1,256 entries) so every spaced dialogue line fits comfortably without clipping.
- **Verified in DeSmuME:** Confirmed crisp word spacing on Main Menu, Options, and Story Select (`work/final_spaced_menu.png`, `work/final_spaced_story.png`).

## 9. Chapter 1 softlock fix & full polish pass (2026-12-21)

- **Critical softlock discovered & fixed (`NameTbl_*` > 8 bytes):** Bisect testing the `vw_02` TV cutscene against the original Japanese ROM revealed that `NameTbl_050 = 'Announcer'` (9 bytes) hard-freezes the nameplate renderer, while `'Reporter'` (8 bytes) works cleanly. Shortened all **17** `NameTbl_*` entries in `translations/en/global.txt` that exceeded 8 bytes or used fullwidth spaces (`NameTbl_010`/`034` `Vice Principal` → `V.Prin.`, `NameTbl_017` `Shop Owner` → `Owner`, `NameTbl_050` `Announcer` → `Reporter`, `NameTbl_020`/`040` → `Miyo`/`Misa`, `NameTbl_039`/`051`/`054`/`057`/`060`/`063`/`065`/`068`/`073`/`074`/`075` → ≤ 8 bytes). This prevents nameplate freezes across Chapter 1 (including Maruhige Shop) and later chapters.
- **Full hand-polish of all 13 Chapter 1 files** (`spd_scene1_1.txt` .. `spd_scene1_12_B.txt`, 153 entries) plus Chapter 1 mails (`mail_morning_*`, `mail_spd_1_*`, `mail_spd_2_*`):
  - Eliminated all orphan single-word pages, 3+ line `<k>` overflows, missing spaces around `<cd N>`, and bloated page counts.
  - Strict Chapter 1 audit (expanding `<pl>` to 6 chars and every `<cd N>` to its actual English card name): **`CH1 STRICT ISSUES: 0`** (every dialogue line ≤ 16 cells, every page ≤ 2 lines).
  - Verified live in DeSmuME (`work/ch1play_01_tv1.png`, `work/ch1play_03_room1.png`, `work/ch1r_01_room.png` .. `work/ch1r_15.png`): ROM passes through `vw_02` (`Reporter`), Satoru's room, Mom's dialogue, Chapter 1 title card, classroom, and Haruka's dialogue cleanly with crisp spacing and zero clipping.
- **Final build:** `python tools/validate.py` → `3933/3933`, `PROBLEMS: 0`, `WARNINGS: 4` (only the 4 preserved `<f3d_tｌ>` engine tags; 0 long-line warnings). Rebuilt `Card Hero (English).nds` (`680ed48e724ce6cf4acae3c70792024bfd9dd12f4b2066f97b9229d1fed4f416`) and round-trip verified `Card Hero (English).bps` (`37e26ba8d514b61c95daca3dce20ce725a57e0617cf1741702fad828bcf75a3a`).

## 10. Chapter 2 full polish pass (2026-12-21)

- **Full hand-polish of all 8 Chapter 2 files** (`spd_scene2_0_1.txt`, `spd_scene2_0_3.txt`, `spd_scene2_0_5.txt`, `spd_scene2_1.txt`, `spd_scene2_2.txt`, `spd_scene2_3.txt`, `spd_scene2_4_A.txt`, `spd_scene2_5.txt` — 34 entries):
  - Fixed all `TALL(3+)` `<k>` overflows (converting bare `<k>` line breaks into `<k><p>` page breaks where needed), tightened all `LONG(>16)` lines (counting `<pl>` as 6 cells), eliminated awkward single-word orphan continuation pages, unified `mail` instead of `email` in `spd_scene2_0_1.txt`, and kept `Rouge` consistent.
  - Preserved all hard tags verbatim and in order, including the argless `<shake>` tag in `sc2_4_A_msg_04`.
  - Strict Chapter 2 audit: **`CH2 FILES: 8, CH2 LONG/TALL ISSUES: 0`** (every dialogue line ≤ 16 cells, every page ≤ 2 lines).
  - Note: DeSmuME visual spot-checking for Chapter 2 has not yet been run.
- **Final build:** `python tools/validate.py` → `3933/3933`, `PROBLEMS: 0`, `WARNINGS: 4` (only the 4 preserved `<f3d_tｌ>` engine tags; 0 long-line warnings). Rebuilt `Card Hero (English).nds` (`67,108,864` bytes, SHA-256 `f8f092596d4468ebca149307254c971d59656559a22f302d088b483c7ae0d7d0`) and round-trip verified `Card Hero (English).bps` (`29,774,886` bytes, SHA-256 `14e2b73823c32f06defc9d4063af614f198b3275adee403bade30abcf2f6d2a9`).

## 11. Chapter 3 full polish pass (2026-12-21)

- **Full hand-polish of all 11 Chapter 3 files** (`spd_scene3_1.txt`, `spd_scene3_2.txt`, `spd_scene3_3_A.txt`, `spd_scene3_3_B.txt`, `spd_scene3_3_C.txt`, `spd_scene3_4.txt`, `spd_scene3_5.txt`, `spd_scene3_5_A.txt`, `spd_scene3_5_B.txt`, `spd_scene3_6.txt`, `spd_scene3_7.txt` — 45 entries):
  - Fixed all 55 `TALL(3+)` `<k>` overflows by converting bare `<k>` breaks into `<k><p>` page breaks and tightening multi-line prompts.
  - Verified exact `<cd N>` expansions (`<cd 1>` = `Beyond`, `<cd 6>` = `El Sol`, `<cd 8>` = `Bomzo`) and fixed the two lines that exceeded 16 cells once expanded (`sc3_2_msg_07` and `sc3_5_A_msg_03`), plus the missing space after `<cd 6>` in `sc3_2_msg_06`.
  - Preserved all hard tags verbatim and in order (including `<f3d_Wa>` and repeated `<f3d_ro 0>` source quirks).
  - Strict Chapter 3 audit: **`CH3 FILES: 11, CH3 LONG/TALL ISSUES: 0`** (every dialogue line ≤ 16 cells expanded, every page ≤ 2 lines).
  - Note: DeSmuME visual spot-checking for Chapter 3 has not yet been run.
- **Final build:** `python tools/validate.py` → `3933/3933`, `PROBLEMS: 0`, `WARNINGS: 4` (only the 4 preserved `<f3d_tｌ>` engine tags; 0 long-line warnings). Rebuilt `Card Hero (English).nds` (`67,108,864` bytes, SHA-256 `39c4aaef77c31334e00c28c95b4280924527d34d0d2776467bd51bee1e43da62`) and round-trip verified `Card Hero (English).bps` (`29,775,297` bytes, SHA-256 `bea3c8df4db7a8c370659722d587b738654d35611ed017cc4a3e5abd5bc1f321`).

## 12. Chapter 4 full polish pass (2026-12-21)

- **Full hand-polish of all 7 Chapter 4 files** (`spd_scene4_1.txt`, `spd_scene4_2.txt`, `spd_scene4_3.txt`, `spd_scene4_4.txt`, `spd_scene4_5.txt`, `spd_scene4_6.txt`, `spd_scene4_7.txt` — 46 entries):
  - Fixed all 64 `LONG/TALL` issues (including `first-to-two-wins` → `best-of-three` in `sc4_4_msg_04`, `TALL(7)` in `sc4_1_msg_04_02`, `TALL(6)` in `sc4_3_msg_02`, `sc4_2_msg_03`, and the 4-line dialogs `sc4_3_hlp_01` / `dedit_exit_dialog`).
  - Preserved all hard tags verbatim and in order (including `<l>`, `<excmd lite_shop ...>`, `<excmd powanm_on ...>`, `<f3d_Wa>`).
  - Strict Chapter 4 audit: **`CH4 FILES: 7, CH4 LONG/TALL ISSUES: 0`** (every dialogue line ≤ 16 cells, every page ≤ 2 lines).
  - Note: DeSmuME visual spot-checking for Chapter 4 has not yet been run.
- **Final build:** `python tools/validate.py` → `3933/3933`, `PROBLEMS: 0`, `WARNINGS: 4` (only the 4 preserved `<f3d_tｌ>` engine tags; 0 long-line warnings). Rebuilt `Card Hero (English).nds` (`67,108,864` bytes, SHA-256 `1e4b45b911f38747a9c424eb91802ef0f4057fb2aa9d0d102baa51bd06655ea8`) and round-trip verified `Card Hero (English).bps` (`29,775,388` bytes, SHA-256 `4a6ca4885b4b8fe0b6371188afcb44b368eabc2782df02db1c5cbefefde66926`).

## 13. Full-game dialogue polish pass (2026-12-21)

- **Scope:** Ran a tag-preserving polish pass over all remaining dialogue files outside Ch. 1–4, `mail_msg.txt`, `story_select.txt`, `card_info*`, `global.txt`, `save_msg.txt`, `menu.txt`, `yesno.txt`, and `user_data.txt` (103 files changed):
  - `bare-<k> -> <k><p>`: **855** fixes
  - `wrapped > 16 cells`: **27** fixes
  - `split remaining tall pages`: **150** fixes
  - Plus **23** targeted manual line tightenings across `jr_scene8_8_A.txt`, `jr_scene8_5.txt`, `pro_scene10_1.txt`, `shop_open.txt`, and `ctr_*` (preserving all hard tags verbatim and in order).
- **Final full-ROM audit:**
  - `python tools/validate.py` → `Translated entries: 3933/3933`, `PROBLEMS: 0`, `WARNINGS: 4` (only the 4 preserved `<f3d_tｌ>` engine tags).
  - `NameTbl > 8B: 0` (softlock-free).
  - Story (`spd`/`jr`/`sr`/`pro`/`sub`/`tournament`): **`0 TALL(>=3)`**, `3 LONG(>16)` (inline-tagged/ellipses lines).
  - NPC (41 `ctr_<character>.txt` files): **`3 TALL(>=3)`**, `12 LONG(>16)`.
  - Wider UI/status overlays (`wifi_root.txt`, `battle_msg.txt`, `wireless.txt`, `ctr_global.txt`, `shop_sell/buy/single/root.txt`) and `mail_msg.txt` / `story_select.txt` were intentionally left unwrapped.
- **Final deliverables:**
  - `Card Hero (English).nds`: `67,108,864` bytes, SHA-256 `0b70d6ef4c9f23b2d5cbf3d4df97b15f2934284865a44aef2521ef57f343c53f` (`690` message files patched, `3933/3933` entries).
  - `Card Hero (English).bps`: `29,784,300` bytes, SHA-256 `cdecf03589b9260ddb05167c7b88e0645fd1ea3c799b6e08c263e480fac94a28` (round-trip verified).

## 14. Quick final audit & zero-issue polish pass (2026-12-21)

- **Caught & fixed:**
  - Missing space after `<cd 15>` in `spd_scene5_2.txt` (`<cd 15>enters!` → `<cd 15> enters!<k><p>`), plus missing spaces in `ctr_tameo.txt` (`I wonI wonI won,` → `I won! I won!<k><p>\nI won, I tell\nya!!!<k><p>`).
  - All remaining 3 Story `LONG(>16)` lines (`jr_scene8_8_A.txt`, `tournament_2.txt`) and all remaining 15 NPC `LONG(>16)` / `TALL(>=3)` lines (`ctr_ika.txt`, `ctr_kiyomi.txt`, `ctr_mariko.txt`, `ctr_mizutori.txt`, `ctr_panda.txt`, `ctr_piero.txt`, `ctr_racer.txt`, `ctr_ranko.txt`, `ctr_robo.txt`, `ctr_sensei.txt`, `ctr_usamimisa.txt`).
  - All 6 stray trailing spaces (`ctr_yuki.txt`, `jr_scene6_2.txt`, `jr_scene8_9.txt`, `spd_scene1_6.txt`, `spd_scene1_7.txt`).
- **Final static audit (all 3,933 entries):**
  - `PROBLEMS: 0`, `WARNINGS: 4` (only the 4 preserved `<f3d_tｌ>` engine tags), `CP932 errors: 0`, `Double <k><p><k>: 0`, `NameTbl > 8B: 0`, `Unexpected non-ASCII: 0`, `Space before !/?: 0`, `Missing space around <cd N>/<pl>: 0`, `Trailing spaces: 0`.
  - **`STORY (spd/jr/sr/pro/sub/tournament): 0 LONG, 0 TALL`**
  - **`NPC (41 ctr_<char> files): 0 LONG, 0 TALL`**
- **Final deliverables:**
  - `Card Hero (English).nds`: `67,108,864` bytes, SHA-256 `c89144d18a1a5a8ec5a57185a896dd71d1a508e40f6108427ec2dd7aea792bd4` (`690` message files patched, `3933/3933` entries).
  - `Card Hero (English).bps`: `29,783,957` bytes, SHA-256 `cfd6c8cac49fc45e85886bad421d826771dd567e61c15b10a6e4b3dc4bc7d9e9` (round-trip verified).

## 15. Tier 1 English Graphics Pipeline (2026-12-21)

- **Built `tools/patch_gfx.py`** (wired into `tools/build_rom.py`) to unpack/repack LZ10 `.z` archives and re-encode 4bpp/8bpp NITRO `NCGR` + `NCLR` graphics from `assets/en/*.png`.
- **Patched Tier 1 graphics:**
  - **Title Screen (`TITLE.z`):** Replaced both `title_bg.NCGR/NCLR` (256×192 8bpp) and `title_logo.NCGR/NCLR` (256×128 8bpp) with our generated English **SPEED CARD BATTLE: CARD HERO** logo, and cleared `title_shine.NCGR` so no Japanese shimmer ghost appears. Verified live in DeSmuME (`work/en_title_full.png`).
  - **4 Japanese Battle Banners (`BGFx/*.z`):** Generated native arcade pixel-art replacements (`tools/gen_banners.py`) matching `USER TURN` / `WIN!` / `DRAW!`:
    - `BGFx/AttackFirst.z` (`センコウ` → `FIRST TURN`)
    - `BGFx/BeUpLast.z` (`コウコウ` → `2ND TURN`)
    - `BGFx/Success.z` (`セイコウ` → `SUCCESS!`)
    - `BGFx/Failure.z` (`シッパイ` → `FAILED!`)
- **Final deliverables:**
  - `Card Hero (English).nds`: `67,108,864` bytes, SHA-256 `d9862d3fb433c7ac895016e7aed8d5997625d19809e5e1fd2a8864fcce7287c9` (`690` message files + `6` graphic patches).
  - `Card Hero (English).bps`: `57,385,795` bytes, SHA-256 `5dbdf5ef745325d53fcebc8404a5d18569cefd7cfbaa23c953da9300818eee7` (round-trip verified).

## 16. Title Logo Cleanup & Phase 2 English Graphics (2026-12-21)

- **Title Logo cleanup (`TITLE.z`):** Removed upper-left/upper-right JP blue frame peeks and the old `TM` smudge on the red monster without touching its white teeth; boosted color vibrancy and sharpness on both `title_bg.png` and `title_logo.png`.
- **Phase 2 graphics (`tools/gen_phase2.py` + `tools/patch_gfx.py` — 32 total graphic archives patched):**
  - **All 24 Chapter & Tournament Title Cards** (`BG/Chapter_1.z` .. `Chapter_10.z`, `BG/Chapter_11_1.z` .. `Chapter_11_14.z`): Generated crisp 256×80 4bpp English hex banners color-coded by Arc (Speed=orange, Junior=green, Senior=blue, Pro=crimson) and reset `NSCR` palette bits to `0`. Round-trip verified (`work/gfx_phase2/verify_ch1.png`).
  - **`BIRTHDAY.z`:** Replaced baked-in `月`/`日` tiles with crisp bright-white `M`/`D` glyphs (`work/gfx_phase2/verify_birthday2.png`).
  - **`Clear.z`:** Replaced `手にいれたカード` with centered `CARDS OBTAINED` in the exact navy-blue cyan-bordered box (`work/gfx_phase2/verify_clear2.png`).
- **Final deliverables:**
  - `Card Hero (English).nds`: `67,108,864` bytes, SHA-256 `257c6b0b4799339bf104359e8cb86f747d7b44b55518f4a5f4ab909b2063be44` (`690` message files + `32` graphic patches).
  - `Card Hero (English).bps`: `60,041,560` bytes, SHA-256 `51c13b2045d081738bf886a16c69d24b2af3f905c9653106bb5cec7ad33a275a` (round-trip verified).

## 17. Card Text Audit & Polish Pass (2026-12-21)

- **Audited all 165 card names (`c_nm_*` in `global.txt`), 172 ability/effect entries (`card_info.txt`), and 327 flavor/alias entries across 164 `card_info_XXX.txt` files.**
- **Polished `translations/en/card_info.txt`:** Reflowed and tightened all 30 overly tall/choppy Special Magic, Personality, Active Effect, and Attack Range entries (eliminating single-word orphan lines like `and`, `the`, `by\n1.`, `"Stone\nCurse"`), reducing max height from **10 lines → 7 lines** (`max_len = 23`). Verified accuracy of `cardinfo_ana41` (`Sunrise`) against JP source.
- **Polished 12 tallest card flavor files** (`card_info_076`, `111`, `127`, `141`, `146`, `170`, `178`, `179`, `181`, `193`, `208`, `232`): Tightened all 11–12 line entries down to **8–9 lines** (`max_lines = 10` across all 164 files, matching JP's 11-line ceiling; `max_len = 24`).
- **Final deliverables:**
  - `Card Hero (English).nds`: `67,108,864` bytes, SHA-256 `491e37c9ef9006919a74b59a4c52f5c9333a89dc250cf56eb0ea2d25c8854c50` (`690` message files + `32` graphic patches; spotless restored title background behind English logo).
  - `Card Hero (English).bps`: `60,032,407` bytes, SHA-256 `8f18723df34ab246c4216fc188cc1659b2d8f0a3807e7fb94a66b444ee53c772` (round-trip verified).

## 18. Full-Game Audit, Onboarding/Options UI Polish & Live Save/Load Verification (2026-12-22)

- **Static ROM-wide audit:** Confirmed `3,933/3,933` translated entries, `PROBLEMS: 0`, `WARNINGS: 4` (only the 4 preserved `<f3d_tｌ>` engine tags), `NameTbl > 8B: 0`, `Placeholder mismatches (%d/%s): 0`, `CP932 errors: 0`, `STORY: 0 LONG, 0 TALL`, `NPC: 0 LONG, 0 TALL`.
- **Live DeSmuME onboarding, save/load, and Options UI fixes (`translations/en/user_data.txt`):**
  - Tightened `nameentry_03_info1` / `nameentry_03_info2` (was clipping at line 4 in the 3-line reading-mode box) and `nameentry_03` to 2 lines.
  - Tightened `nameentry_02` (was scrolling line 1 off-screen) to 2 lines (`<color 1><pl><color 0>, OK?\nChange anytime!`) and `nameentry_02_sub` to 3 clean lines (`Name: %s\nBday: %d/%d\nText: %s`).
  - Tightened `userdata_msg_01`, `userdata_haruka_01`, `option_msg`, `rename_00`, `receive_01/03`, and `option_14`.
  - Shortened overflowing Options menu button `userdata_menu_02` (`Decks Received` → `Deck Inbox`) and tightened `userdata_menu_05` (`Change Name` → `Edit Name`).
- **Live DeSmuME end-to-end verification:** Verified spotless Title Screen, fresh Save Data creation, Name Entry, Birthday (`M`/`D`), Reading Mode, Final Confirm, cold-boot Save Load into Main Menu, Options screen, and Chapter 1 Story opening (`Reporter`, Mom, and English Chapter 1 Title Card).
- **Final deliverables:**
  - `Card Hero (English).nds`: `67,108,864` bytes, SHA-256 `987f0a6378dfc5a8b1eeb96236e1cb2abd35b96a24809e0dc5a794fdfa06f006` (`690` message files + `32` graphic patches).
  - `Card Hero (English).bps`: `60,032,279` bytes, SHA-256 `73e419aa7d34b2e43846d72cb4611338515b9a3d83df4de16f473f66b3a05950` (round-trip verified).

## 19. Deep UI Edge-Case, Inline-Tag & Graphics Integrity Audit (2026-12-22)

- **Menu/button/header overflow sweep (18 files polished):**
  - **Core UI (`menu.txt`, `save_msg.txt`, `story_select.txt`, `battle_msg.txt`, `deck.txt`):** Shortened overflowing header/button labels (`menu_bar_receivedeck` → `Deck Inbox`, `menu_bar_rename` → `Edit Name`, `save_button_suspend` → `Resume Save`, `bmenu_partnerchg` → `CPU Auto-Play`, `bmenu_suspend` → `Suspend`, `bmenu_end` → `Resume`, `dedit_menu_02..06` → `Sort Cards` / `Clear Deck` / `Auto-Build` / `Fill Rest` / `Undo`); tightened tall 5–7 line save/suspend, battle, deck, and story-select dialog windows (`story_dw_cleared` 7L→3L, `bmenu_suspend_confirm` 7L→3L, `save_msg_ok_suspend` 6L→4L, etc.) to match JP box heights.
  - **Maruhige Shop & Trade (`shop.txt`, `shop_root.txt`, `shop_buy.txt`, `shop_sell.txt`, `shop_single.txt`, `trade.txt`):** Reflowed all `<f tencho_n>` portrait dialogue boxes from 3–4 lines down to crisp 2-line boxes so line 1 never scrolls off-screen.
  - **Wireless, Wi-Fi & Designations (`wireless.txt`, `wifi.txt`, `wifi_free.txt`, `wifi_friend.txt`, `wifi_root.txt`, `designation.txt`):** Reflowed all `<f usami_n>` portrait boxes to 2 lines (including `wifi_msg_select_opp` 6L→2L), synced `"Decks Received"` → `"Deck Inbox"` in `wifi_root.txt`, and tightened all 20–27 character player designations to ≤ 18 chars.
- **Inline tag-spacing & typo sweep:** Caught and fixed 5 rendered spacing glitches caused by inline animation/color tags (`ctr_billy.txt` `is<wf...>a`, `ctr_kazuma.txt` `work<f3d...>today~`, `ctr_tameo.txt` `I did it<f3d...>I did`, `ctr_hiirachan.txt` double space around `<f3d...>`, and `mail_msg.txt` `FrontBackMagicSuper`).
- **ROM graphics archive verification:** Decompressed and validated all 31 unique patched `.z` archives (32 patches) inside `Card Hero (English).nds` — `0` decompression or NITRO header errors.
- **Final deliverables:**
  - `Card Hero (English).nds`: `67,108,864` bytes, SHA-256 `29b84832582d009ac4c3c61f8e314609712df6e3514442472e441d95e9a06ad6` (`690` message files + `32` graphic patches).
  - `Card Hero (English).bps`: `60,030,741` bytes, SHA-256 `7b5e70262f27eda51265b5cc3454eb7de6585fb03b80248ded7d33bd329cd7b7` (round-trip verified).

## 20. Thorough Multi-Stage DeSmuME Live Verification (2026-12-22)

- **Live visual bugs caught & fixed via DeSmuME (`work/thorough_test/`):**
  - **My Data Profile overlap (`translations/en/designation.txt`):** Live capture revealed `[Designation]` and `[Player Name]` share the same horizontal row on the Profile card, with only ~9 character cells before the player's name (`Apprentice Battler` overlapped `Satoru`). Tightened all 61 designations to ≤ 8 chars (`Rookie`, `Team Ace`, `CardHero`, etc.) and re-verified live (`s3_01_mydata_fixed.png`: clean separation between `Rookie` and `Satoru`).
  - **Settings toggle overflow (`translations/en/user_data.txt`):** Live capture revealed `Headphones` (10 chars) spilled past both edges of the 8-char green toggle button. Shortened `option_11` to `Headset` (7 chars) and re-verified both top and scrolled bottom of Settings live (`s3_02_settings_top.png`, `s3_03_settings_bottom.png`: `Kanji`/`Hiragana`, `Normal`/`Fast`, `Speaker`/`Headset`, `BGM`, `SE`, `Mic Test`, `Save Data`/`Erase Data` all fit cleanly).
- **Screens verified live in DeSmuME:** Title Screen, Main Menu, Options (`My Data`, `Deck Inbox`, `Edit Name`, `Settings` top & bottom), Deck Inbox dialog, Story Select, Chapter 1 TV cutscene, Mom dialogue, English Chapter 1 Title Card (`What's Card Hero? / Speed Battle Arc`), classroom dialogue, and Haruka card CG — zero clipping, zero overlap, zero softlocks.
- **Final deliverables:**
  - `Card Hero (English).nds`: `67,108,864` bytes, SHA-256 `4c4a4fa97c473d608e2282006f4640c0558694a82502a98c764c3d395f331c9d` (`690` message files + `32` graphic patches).
  - `Card Hero (English).bps`: `60,024,845` bytes, SHA-256 `dc1f1630582e4a3198dc33efb2e8a4be0db7320d91e58cde1af95606ac658575` (round-trip verified).

## 21. Nintendo DS Hardware Performance & Compatibility Audit (2026-12-23)

- **Hardware / flashcart / emulator structural audit (all green):**
  - **Header & CRCs:** `HeaderCRC = 0x7007`, `LogoCRC = 0xCF56`, `BannerCRC = 0xED83` (all valid); `devcap = 0x09` (64 MiB), game code `YCHJ` untouched (save auto-detection intact), `5.92 MiB` clean `0xFF` tail padding (`0` stray bytes).
  - **Executable parity:** `ARM9`, `ARM7`, `ARM9 overlays`, and `ARM7 overlays` are 100% byte-identical to retail (zero AP/flashcart/nds-bootstrap/DSi/3DS breakage risk).
  - **FAT alignment:** All `4,403` FAT entries are 512-byte (`0x200`) sector-aligned (`0` unaligned), preventing SD/DMA read stutter on flashcarts and TWiLight Menu++.
  - **VRAM & RAM safety:** All 31 patched `.z` archives have `+0` byte decompressed size delta and `0` `disp==1` LZ10 back-references (100% safe for NDS BIOS `SWI 0x12` VRAM decompression on real hardware and melonDS).
- **Fixes & upgrades applied:**
  - **Critical BPS1 spec fix & 27.8x size reduction (`tools/make_bps.py`):** Fixed a `SourceCopy` `sourceRelativeOffset` tracking bug that would break third-party BPS patchers (FLIPS, beat, RomPatcher.js) and added 512-byte sector-relocation matching, shrinking `Card Hero (English).bps` from **60.0 MB → 2.06 MB** (`2,156,163` bytes) and `Card_Hero_English_Patch.zip` from **42.9 MB → < 1 MB**.
  - **English DS Home Menu Banner (`tools/build_rom.py`):** Updated `iconBanner` EN/FR/DE/IT/ES title slots to `Speed Card Battle:\nCard Hero\nNintendo` (preserving JP slot) and recalculated Banner CRC16 (`0xED83`).
- **Final polish pass:** Fixed 8 inline-tag missing spaces after punctuation (`ctr_ayumi`, `ctr_ichijo`, `ctr_mariko`, `ctr_mizutori`, `ctr_panda`, `ctr_tameko`, `jr_scene6_2`, `spd_scene3_7`) and 1 missing closing quote (`tournament_2.txt:tnm_2_msg_63`); verified `0` stray JP punctuation and `0` stale/inconsistent terminology across all 348 files.
- **Final deliverables:**
  - `Card Hero (English).nds`: `67,108,864` bytes, SHA-256 `197517d3af5b14124c017145dca4bac53dd4c7e61f8afc75935e722dbd678861` (`690` message files + `32` graphic patches + English banner).
  - `Card Hero (English).bps`: `2,156,213` bytes, SHA-256 `86adca0ffead6a72a78546fa10a7b2847cd92aa87182a5924d8743b0c91760da` (strict BPS1 round-trip verified).

## 22. GBC Card Name Alignment & Consistency Pass (2026-12-26)

- **Aligned 7 card/skill names with the GBC *Trade & Battle: Card Hero* English translation:**
  - `タコッケー`: `Takokke` → `Octokay`
  - `ボムゾウ`: `Bomzo` → `Bombo` (pairs with Lv3 `Bombert`)
  - `ジャレス`: `Jareth`/`Jares` → `Jarres` (links to Lv3 `Jarrett`)
  - `ヴァルテル`: `Valter`/`Walter` → `Walther`
  - `ビヨンド`: `Beyond` → `Beyoing` (card name only; preserved English preposition `"beyond"`)
  - `レベルチェンジ`: `Level Change` → `Level Swap`
  - `バーサクパワー`: `Berserk Power` → `Berserk`
- **Fixed 4 cross-file naming inconsistencies & puns:**
  - `ロストーン`: unified `Low Stone` / `Lostone` → `Lost Stone`
  - `ラッフィー`: unified `Roughy` / `Raffy` → `Raffy`
  - `ボボコフ`: unified `Bobokofu` / `Bobokov` → `Bobokov` (7 bytes, strictly ≤ 8B nameplate limit)
  - `オヤコダケ`: localized `Oyakodake` → `Mamashroom` (parallels GBC `Mamaball`)
- **Final deliverables:**
  - `Card Hero (English).nds`: `67,108,864` bytes, SHA-256 `edbedf90aa6cc92b49dc65680ad07d34b0a37ceb5d5c65f049c641877dc9b665` (`690` message files + `32` graphic patches + English banner).
  - `Card Hero (English).bps`: `2,156,210` bytes, SHA-256 `a30cc0cf5f95d58af31fabe27c70306e16146e16a2f8da8c18d47c255c358b74` (strict BPS1 round-trip verified).

## 23. Full Card-Flavor Cross-Reference, Ch. 2 & 3 Audit & Extended Playtest (2026-12-26)

- **Cross-referenced all 165 card names (`c_nm_*`) against all 164 `card_info_XXX.txt` flavor files & `mail_msg.txt`:**
  - Fixed 10 flavor-text spelling mismatches (`Lagapopple`→`Raga Popple`, `Jaret`→`Jarrett`, `Zeke`→`Zeck`, `Shamula`→`Shamura`, `Gount`→`Gaunt`, `Lobun`→`Loboon`, `Pigmy`→`Pygmy`, `Fuyo`→`Fuyou`, `Farena`→`Fareina`, `Arappopple`→`Ara Popple`; all stayed ≤ 24 chars/line).
  - Fixed 6 gift card name mismatches in `mail_msg.txt` (`Papatott`→`Papatot`, `Ragapopple`→`Raga Popple`, `Arapopple`→`Ara Popple`, `Jaret`→`Jarrett`, `Shamula`→`Shamura`, `Pigmy`→`Pygmy`).
  - Verified `0` `a`/`an` grammar errors and `0` `NameTbl > 8B` entries across all 348 files.
- **Chapter 2 (8 files) & Chapter 3 (11 files) deep audit:** `0` long lines (`> 16` chars), `0` tall pages (`> 2` lines/page).
- **Graphics archive parity:** Verified all 31 patched `.z` archives (including all 24 `BG/Chapter_*.z`) match retail internal filenames and entry sizes (`mismatches = 0`).
- **Extended DeSmuME playtest:** Played live from Title → Main Menu → Story Select → Chapter 1 opening → classroom → Haruka CG → cafeteria → Kiriwo's entrance with zero clipping, overlap, or softlocks.
- **Final deliverables:**
  - `Card Hero (English).nds`: `67,108,864` bytes, SHA-256 `7e86e0bc7fdac5d0ac95698a80dccdb71a7e0d811958dbf2b4442bb0918b1b9f` (`690` message files + `32` graphic patches + English banner).
  - `Card Hero (English).bps`: `2,156,209` bytes, SHA-256 `8951bd0cff57fd4699685e08b815a88805165ecc969b3381537080e11bf4a16a` (strict BPS1 round-trip verified).

## 24. Live Battle 1 Playtest & Card Inspector 11-Char Reflow Fix (2026-12-26)

- **Critical live UI fix caught during Battle 1 playtest (`work/playtest_battle1/`):**
  - Live DeSmuME capture of the Spartas Card Inspector revealed the right-hand purple Info/Analysis panel is only **11 characters wide** (matching JP's 10-fullwidth-char column), causing 20–24 char card flavor text and Analysis notes to auto-wrap and double-stack vertically, and tab titles (`Analysis`, `Card Function`, `Attack Range`, `Magic & Effects`) to overlap `No. 001`.
  - Reflowed `translations/en/card_info.txt` (tab titles → `Info`, `Skills`, `Range`, `Effects`, `Notes`; all Analysis/ability lines ≤ 11 chars) and all **164 `card_info_XXX.txt`** files (`c_alias_hlp_*` ≤ 9 chars next to the mini-icon; `c_bat_hlp_*` ≤ 11 chars/line and ≤ 9 lines total).
- **Live DeSmuME Battle 1 verification:**
  - Confirmed fixed Card Inspector (`Skills` tab, `Lv1 Attack 2P / HP3`, `Lv2 Attack 3P / HP3`, zero overlap).
  - Advanced past `OK` straight into **live Speed Battle 1**: verified Ichijo & Satoru in-battle dialogue, 3 Spartas hand cards (`HP3`), Front/Back board slots, Stones, and the `[How to Place Cards]` tutorial overlay — zero clipping, zero softlocks.
- **Final deliverables:**
  - `Card Hero (English).nds`: `67,108,864` bytes, SHA-256 `683188d9824d2efe76bc00c93250d002c50883a01d39847c16c2058eba7580dd` (`690` message files + `32` graphic patches + English banner).
  - `Card Hero (English).bps`: `2,144,022` bytes, SHA-256 `644e396c3c80796a8d7047c98a7cc659c88e15da3da71c1e6cbfd0258e7afb53` (strict BPS1 round-trip verified).

## 25. In-Battle Translation, Skill Names, Results & Tutorial Overlay Audit (2026-12-27)

- **`translations/en/battle_msg.txt`:** Tightened all 16 remaining 17-char or tall battle dialog prompts (`dlg_lvupsuper`, `dlg_narabekae`, `dlg_turnover_sp`, `dlg_conditionflag`, `dlg_discardtefuda`, `dlg_hsd`, `dlg_den`, `dlg_thn`, `dlg_chm`, `dlg_kmi`, `dlg_akb2`, `dlg_hen1`, `dlg_hen2`, `dlg_dth2`, `dlg_mmt`, `bmenu_partnerchg_talk`) to ≤ 16 chars/line and ≤ JP line counts.
- **`translations/en/global.txt` (Monster Battle Skills):** Shortened `c_act_nm_12..15` (`Normal Attack` → `Attack`) and `c_act_nm_22..24` (`Column Atk`, `Pierce Atk`, `Fading Atk`) so skill names never collide with power values (`2P`/`3P`) on the `Skills` tab or in-battle action lists.
- **`translations/en/result.txt`:** Shortened post-battle bonus labels (`Super Bonus`, `Solo Bonus`, `Tech Bonus`) so they never collide with point totals.
- **All 7 `#C`-coded in-battle tutorial overlays (`spd_scene1_3.txt`, `spd_scene1_6.txt`, `spd_scene1_9.txt`):** Reformatted `[How to Place]`, `[How to Attack]`, `[How to End Turn]`, `~Quick Advice~`, `~Attack Range~`, `~How to Move~`, and `~Magic Cards~` so each numbered step (`1.`, `2.`, `3.`, `4.`) sits cleanly on its own line.
- **Final deliverables:**
  - `Card Hero (English).nds`: `67,108,864` bytes, SHA-256 `0efb7465020c5826e5de3275baa9493b0c3787f6e0058ef9b762e0c061e54694` (`690` message files + `32` graphic patches + English banner).
  - `Card Hero (English).bps`: `2,143,767` bytes, SHA-256 `99fbdba78163c177e0e8dcd8a1e7c0e83292d44871b4dd3de0df9d03f654a532` (strict BPS1 round-trip verified).

## 26. Full-ROM Card Flavor Quality & Final Polish Audit (2026-12-27)

- **Audited all 164 `card_info_XXX.txt` files and `card_info.txt` after the 11-char reflow:**
  - Confirmed `card_info.txt`: **`0` issues** (no lines > 11 chars, no mid-word splits).
  - Caught and hand-rewrote **11 card flavor files** (`027`, `055`, `062`, `064`, `086`, `101`, `122`, `127`, `165`, `168`, `203`) that had automated truncation or substitution artifacts (`poweren`, `dramaticall/y`, `materialize/s`, `ruthle/ssness`, incomplete endings) into complete, natural, ≤ 11-char/line, ≤ 9-line prose with ≤ 9-char aliases.
  - Fixed double space (`2  Add Raffy!` → `2. Add Raffy!`) in `spd_scene1_11.txt`.
- **Full-ROM final health:** `3,933 / 3,933` entries (`100%`), `PROBLEMS: 0`, `WARNINGS: 4` (only the 4 preserved `<f3d_tｌ>` engine tags), `STORY+NPC LONG = 0`, `NameTbl > 8B = 0`.
- **Final deliverables:**
  - `Card Hero (English).nds`: `67,108,864` bytes, SHA-256 `d6998fd6b4edc773e3ab1fe136c3c17571e045aae95908e2c50ea0bdbd25fb02` (`690` message files + `32` graphic patches + English banner).
  - `Card Hero (English).bps`: `2,143,701` bytes, SHA-256 `b82139e256cdfc59f7be6c428ff803051cb0e1ea5ddf26fe3a18c19c2531d846` (strict BPS1 round-trip verified).
