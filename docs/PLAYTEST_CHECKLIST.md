# Playtest Checklist — Card Hero (English)

Use the final `Card Hero (English).nds` (not `work/test_en.nds`).

## Setup

- Emulator used during the audit: `C:\Users\allen\Downloads\desmume-0.9.13-win64\DeSmuME_0.9.13_x64.exe`
- Launch helper: `python work/launch_emu.py "Card Hero (English).nds"`
- Screenshot: `python work/emu_ctl.py shot shot_name.png` (file is written in `work/`)
- Input helpers: `python work/emu_ctl.py key a 0.5`, `key start 0.5`, `click X Y 0.5`
- In `emu_ctl.py`: `a` = Z key, `b` = X key, `start` = Enter.
- DeSmuME created save data automatically when starting a new game during the audit; if the intro replay is not wanted, reuse the existing emulator save or test cleanly with a fresh save file.

Legend: `[x]` checked during the quick audit, `[ ]` still to verify.

## A. Boot / system / UI

- [x] ROM boots to the title screen; `Touch Start!` renders in English.
- [x] Main menu loads: `0p`, `What should I do?`, `Story`, `Options` are English.
- [ ] Both reading modes: select `Kanji` and `Hiragana` during name entry and confirm both show English text in the same scene.
- [x] Name entry: default name, confirmation screen, birthday screen render English.
- [ ] Name entry keyboard still shows kana (known limitation) — verify default name workflow is usable.
- [x] Reading-mode selection: `Kanji` / `Hiragana` option info boxes no longer overlap (after reflow).
- [ ] Mic test screen (`Options`): check the reflowed `mictest_*` lines fit/do not clip.
- [ ] Options screen: all settings/help text fits its box.
- [ ] Save data creation overlay: `Creating save data. Please wait a moment.` fits in the small centered window (reflowed).
- [ ] Suspend save flow: `Suspend for now` → confirm dialog → save overlay → `Data saved for now.` fit without clipping.
- [ ] Return-to-menu flow: force-quit warning / `Resume Suspended` wording fits and button label is not clipped.
- [ ] Error messages (`Read error.` / `Write error.` / saving failed) fit their dialogs (not naturally triggerable; inspect visually if possible).
- [ ] Title/menu baked graphics: title logo and some button sprites remain Japanese (known limitation).

## B. Main menu / internal monologue

- [x] `menu_msg_*` lines reflowed to short lines.
- [ ] Advance through the main menu internal-monologue messages (menu states as story progresses); verify no clipped/overlapping lines. Top-priority files: `menu.txt`.
- [ ] Verify colored keywords (`<color 1>Center Mall<color 0>`, `<color 1>Phantom Master<color 0>`) still color the full phrase after splitting across lines.

## C. Story / dialogue

The audit did **not** reflow story dialogue lines; many are still longer than the observed narrow dialogue box. Treat this as the main QA target.

- [ ] Speed chapter scenes (`spd_scene*.txt`): dialogue fits the top/bottom dialogue box; no right-edge clipping; no repeated names/wrong `<pl>` substitution.
- [ ] Junior chapter scenes (`jr_scene*.txt`), especially `jr_scene6_2.txt` (78 lines >30).
- [ ] Senior chapter scenes (`sr_scene*.txt`).
- [ ] Pro chapter scenes (`pro_scene*.txt`), including the Pro Rules remaining-win messages (`1 more win`, `2 more wins`, ..., `10 more wins`).
- [ ] Sub-scenarios (`sub_*.txt`) and mail-trigger scenes.
- [ ] Check `<pl>` name substitution: default `Satoru` and a longer custom name.
- [ ] Check scenes with preserved odd tags (fullwidth `ｌ` in `<f3d_tｌ N>`, `<f3d_Wa>`, `<f3d_tl>` without args, etc.) for crashes or missing sprites.
- [ ] Story save/suspend prompts in context (same small-box limits as `save_msg.txt`).

## D. NPC hub dialogue (`ctr_*`)

For each NPC: greeting rank 1+, battle start/win/lose pages, draw, rematch/final, trade start/please/ok/ng, goodbye. Prioritize files with many >30-char lines from `docs/AUDIT_REPORT.md`.

- [ ] `ctr_sensei`
- [ ] `ctr_tameo`
- [ ] `ctr_kiriwo`
- [ ] `ctr_makoto`
- [ ] `ctr_kyoto` (long lines, several tag quirks)
- [ ] `ctr_haruka`, `ctr_ichijo`, `ctr_tokita`
- [ ] `ctr_yuki`, `ctr_tameko`, `ctr_narimiya`, `ctr_takumi`, `ctr_mario`, `ctr_ika`
- [ ] `ctr_ranko`, `ctr_jockey`, `ctr_kiyomi`, `ctr_billy`, `ctr_mariko`, `ctr_komai`
- [ ] `ctr_robo`, `ctr_kisaragi` (check fullwidth-tag lines)
- [ ] `ctr_reggae`, `ctr_sennin`, `ctr_panda`, `ctr_racer`, `ctr_kurama`
- [ ] `ctr_usamimisa`, `ctr_mizutori`, `ctr_bobokofu`, `ctr_tawarada`, `ctr_mustafa`, `ctr_uzumasa`, `ctr_tomoya`, `ctr_hiirachan`, `ctr_sugiyama`, `ctr_kazuma`, `ctr_fukumen`, `ctr_usami`
- [ ] `ctr_info` profile/comment text: check whether the profile pane is wide enough for the 111 lines >30; if not, reflow separately.

## E. Battle / cards / deck / collection

- [ ] Battle prompts and dialogs (`battle_msg.txt`): turn order, discard, targeting, Super Card/Assist prompts, level-up, draw/win/lose overlays.
- [ ] Result overlay (`*_resultN` in story files): names, `×`/`○`, `<orn>` tags and alignment intact.
- [ ] Card names/help (`global.txt`, `card_info.txt`): card list and detail pane.
- [ ] Card flavor/helper text (`card_info_XXX.txt`) in collection/detail view.
- [ ] Deck editor (`deck.txt`) and deck names (`deck_name.txt`): check long deck names in tight list rows.
- [ ] Collection / card shop / pack opening / single card / Blend-kun / selling flows (`shop*.txt`), especially `shop_open.txt` dialogue with 96 long lines.
- [ ] Tutorial messages (`tutorial.txt`).

## F. Mail / tournament / tournament hub

- [ ] Mail list and mail viewer (`mail_msg.txt`): verify mail pane wrapping/scroll; 404 lines are >20 chars. Tutorial mails were reflowed only for escape/punctuation, not full width.
- [ ] Tournament intro/rules (`tournament_1.txt`, `tournament_2.txt`) — many long lines.
- [ ] Tournament bracket / result screens and tournament hub dialogue.
- [ ] Story select (`story_select.txt`) descriptions, titles and chapter list.
- [ ] Designations (`designation.txt`) in profile/list rows.

## G. Wireless / Wi-Fi

- [ ] Wireless menu and prompts (`wireless.txt`).
- [ ] Wi-Fi menu, friend list, free battle, recipe exchange (`wifi*.txt`).
- [ ] Actually connect two emulators/consoles if possible; otherwise at least verify every screen's text layout offline.

## H. Reflow QA rule of thumb

From the audit screenshots:

- Narrow portrait/dialogue boxes and small centered save windows: target **≤18–20 visible ASCII characters** per line.
- Wide/help boxes: target **≤24–28 characters**; measure the specific screen if unsure.
- Always hard-wrap with newlines; do not rely on the engine to wrap English safely.
- Preserve every non-soft `<...>` tag in exact order (`<k>`, `<p>`, `<pl>` are soft). Never translate or reorder tags.
- If a page grows too tall, split at a pause with `<p>` or `<k><p>` and retest.

## Sign-off template for a playtest pass

```
Build tested:
Emulator / save state:
Tester / date:
Reading mode(s) tested:
Screens/quests completed:
Issues found (file:key, screenshot, severity):
Reflowed in this pass:
Validator result (Translated / PROBLEMS / WARNINGS):
Rebuilt ROM + BPS? (Y/N, sizes/hashes):
```
