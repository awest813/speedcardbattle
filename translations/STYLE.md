# Card Hero (DS) — English Translation Style Guide

## Goal
Natural, readable English for a kids/teen card-battle RPG. Keep the friendly,
energetic tone. Satoru is an enthusiastic elementary-school kid; don't make him
sound like an adult. NPCs each have distinct voices (see GLOSSARY.md).

## Hard technical rules (DO NOT BREAK)
1. Output format is exactly:
   ```
   === key_name
   English text here, possibly multiple lines.
   <tags preserved>
   ```
   One blank line between entries. Keys must be copied EXACTLY from the source.
2. Every `<...>` control tag must be preserved verbatim and in the same order.
   Examples: `<p>`, `<k>`, `<wf 30>`, `<se 12>`, `<color 1>`, `<color 0>`,
   `<f satoru_n>`, `<f3d 0 haruka_01>`, `<f3d_i 0>`, `<win_on>`, `<win_off>`,
   `<bgm 100 0>`, `<bgm_stop normal>`, `<excmd ...>`, `<j some_key>`, `<pl>`,
   `<l_l>`, `<center>`, `<s 0>`, `<shake 20>`, `<sof>`, `<son>`, `<fo_m vf>`.
   NEVER translate, reorder, delete, or invent tags.
3. Preserve printf placeholders exactly: `%s`, `%d`, `%2d`, `%3d`, `%4d`, etc.
   `<pl>` is replaced by the player's name at runtime — keep it as `<pl>`.
4. Keep any fullwidth-space padding (`　`, U+3000) that the source uses for
   layout, especially trailing padding in save/system messages.
5. Use normal ASCII spaces between English words (they render fine). Do NOT
   replace them with fullwidth spaces.
6. Line length: **hard-wrap every visible line at spaces with `\n`**. The game
   does not reliably auto-wrap English: long lines are clipped or overlap.
   Observed limits in DeSmuME:
   - narrow portrait/dialogue and small centered save boxes: **~18–20 ASCII
     characters per line** (plan for 18 to be safe);
   - wider help/menu/profile panes: roughly **24–28 characters**; measure the
     specific screen if unsure.
   Do not assume the old 24–28 figure applies everywhere. Keep `<p>` / `<k>`
   page/wait boundaries in the same places when possible; if a page grows too
   tall, split at a natural pause with `<p>` or `<k><p>` and verify in-game.
7. Do not translate the `=== key` lines, file names, or anything inside `<...>`.
8. If a source value is empty or only tags, output it unchanged.
9. Keep ellipses as ASCII `...`, use ASCII `!` and `?` naturally. Avoid smart
   quotes, em dashes (U+2014 is not CP932-encodable), and fullwidth punctuation.
   Use straight ASCII quotes/apostrophes.

## Encoding and special characters

- Everything must encode as CP932. Do not add characters outside CP932 (for
  example em dash U+2014 fails to build).
- Avoid `…`, `・`, `※`, `【】`, `？` in new text: use `...`, `-`, `*`, `[]`, `?`.
- Preserved fullwidth spaces (`　`, U+3000) are allowed where the source uses
  them for layout padding.
- Intentional decorative UI symbols already in the patch may stay:
  `★ ☆ ♪ × ○ ● ■ ① ② ③ ④ ↓ →`.
- Never edit characters inside `<...>` tags, including source tag typos such as
  the fullwidth `ｌ` in `<f3d_tｌ 2>`; the validator requires exact tag matching.

## Tone / voice
- Satoru: upbeat, a little cocky, kid slang OK ("Awesome!", "Let's go!", "Huh?").
- Haruka: cheerful, supportive friend.
- Kiriwo: cool, confident rival.
- Kurama: calm mentor / club advisor.
- Usami: polite tournament announcer.
- Master / masked figures: mysterious, dramatic.
- Shop owner (Tencho): friendly merchant.
- Mom (haha): warm, nagging parent.

## Terminology (see GLOSSARY.md for names)
- カードヒーロー -> Card Hero
- マスター -> Master (the player's avatar card / life points)
- モンスター -> monster
- マジックカード -> Magic Card
- スーパーカード -> Super Card
- レベルアップ -> Level Up
- アシスト -> Assist
- ペナルティ -> Penalty
- デッキ -> Deck
- ドロー -> Draw
- ターンエンド -> End Turn
- ジュニアルール -> Junior Rule
- シニアルール -> Senior Rule
- プロルール -> Pro Rule
- スピードかん -> Speed Rule / Speed battle
- センターモール -> Center Mall
- クラマクラブ -> Kurama Club
- マルヒゲ屋 -> Maruhige Shop
- ブーストパック -> Booster Pack
- シングルカード -> Single Card
- ブレンドくん -> Blend-kun
- ランクアップ -> Rank Up
- 全国大会 -> National Tournament
- ワイヤレス -> Wireless
- Ｗｉ－Ｆｉ -> Wi-Fi
- ちゅうだんデータ -> Suspended Data
- なまえ -> name
- 誕生日 -> birthday
