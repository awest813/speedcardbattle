# Character / proper-name glossary

Use these English renderings consistently. NPC internal IDs (used in `<f ...>`
tags) are listed for reference — DO NOT change the tags, only the spoken name
if it appears in dialogue text.

## Main cast
| ID / romaji | English name | Notes |
|---|---|---|
| satoru | Satoru | Player protagonist. `<pl>` also = player name. |
| haruka | Haruka | Childhood friend, cheerful. |
| kiriwo | Kiriwo | Cool rival. |
| kurama | Kurama | Club advisor / mentor. |
| usami | Usami | Tournament announcer, polite. |
| usamimisa | Misa Usami | Usami's relative/assistant. |
| haha | Mom | Satoru's mother. |
| master | Master | Mysterious top player. |
| kamen / fukumen | Masked / Mask | Masked characters. |
| tencho | Shop Owner | Maruhige Shop owner. |
| announcer | Announcer | Battle announcer. |
| sensei | Teacher | School teacher. |
| sennin | Hermit | Old hermit. |

## Other characters (use romaji as English name)
Ichijo, Ika, Kiyomi, Komai, Kyoto, Makoto, Mariko, Mario, Mizutori, Mustafa
(Timothy), Mutsugorou, Narimiya, Pan-ta, Piero, Racer (Shun Hayami), Ranko,
Reggae, Robo, Sugiyama, Takumi, Tameko, Tameo, Tawarada, Tokita, Tomoya,
Uzumasa, Wariorosu, Yuki, Ayumi, Billy, Bobokofu, Erika, Hiira-chan, Jockey,
Kazuma, Kisaragi.

- `wariorosu` is a Wario-like character; render as "Wariorosu" (keep the joke).
- `mario` is a Mario cameo; render as "Mario".
- `piero` = clown; render as "Piero".
- `ika` = squid man; render as "Ika".
- `fukumen` = masked Royal Pouch student(s); render as "Fukumen" in tags/names.
- `hiirachan` = ghostly little girl; render as "Hiira-chan".
- `panda` = Pan-ta (use `Pan-ta` / `Pan-ta-kun`, not "Panta").
- `mustafa` = Timothy (his real name; he cosplays an Egyptian character).
- `ctr_info.txt` already contains the full translated personal names for the
  profile screen; match those when a full name appears in dialogue.

## Places / organizations
- センターモール -> Center Mall
- クラマクラブ -> Kurama Club
- マルヒゲ屋 -> Maruhige Shop
- カードヒーロー部 -> Card Hero Club
- 全国大会 -> National Tournament
- 門広中学校 -> Kadohiro Middle School
- 私立ロイヤルパウチ学園 -> Royal Pouch Academy
- ひまわりヶ丘遊園地 -> Himawari Hill Park
- 生米神社 -> Namamai Shrine
- 深酒神社 -> Fukazake Shrine
- 「稚緯夢ＣＨ」 -> Chiimu CH

## Key terms / cards
- ブレンドくん -> Blend-kun
- マスターＸ -> Master X
- 幻のマスター -> Phantom Master
- マジカルマスター -> Magical Master
- ワンダーマスター -> Wonder Master
- プロフェッショナルルール / プロルール -> Professional Rules / Pro Rules
- マッド・ダミー -> "Mad Dummy" (`global.txt` `c_nm_131`)
- ラッフィー -> "Roughy" (`card_info_068`)
- ポリスピナー -> "Polis Spinner" (one word split: `Polis Spinner`, never `Polispinner`)
- ドンガドンガ -> Donga Donga (keep repeated card name)

## Card names
Card names live in `global.txt` (`c_nm_XXX`) and `card_info*.txt`. Story files:
if a card name appears in dialogue and an English name already exists in
`translations/en/global.txt`, use it; otherwise romanize the Japanese name and
keep it short. When the source uses `<cd N>`, keep `<cd N>` rather than
spelling out the card name.
