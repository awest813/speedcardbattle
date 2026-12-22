import textwrap

CARDS = {
181: ("Mutan, the younger sister of the two who inherit 4000 years of assassination martial arts. Feisty, she and her sister are like yin and yang. Their combination in battle is gorgeous, and enemies are captivated by its beauty.", "I'm Mutan, the Little Sister!"),
183: ("Unlike magic that lowers an enemy's raised level, this card is used predictively before the enemy levels up. It can also be used on yourself: you can no longer have your level lowered.", "Block the Enemy's Chance"),
184: ("If only you could be reborn... If only you could act one more time... The magic that grants that dream is \"Rebirth.\" Its effect is immense. One of the forbidden magics.", "Return from Action"),
185: ("A beast with an eagle's upper body and a lion's lower body. It excels at ranged attacks with its wings. But perhaps due to its heavy lower body, it can't return to its original spot and must land farther back.", "Bird or Beast?"),
187: ("No matter how ironclad the wall, an attack always does damage... but this magic card transcends even that rule. However, it can only be used on a monster that has not acted yet.", "Absolute Defense"),
188: ("The ultimate gyro machine with movement performance pushed to the limit. Its agility reaches super-high speed, finally realizing the dream of 3 actions that no monster had achieved before.", "Ultimate 3 Actions"),
189: ("At its nose is the ultra-hard Astro Horn. Anyone pierced by that powerful horn is destroyed in one blow. Better not stand before Gigantas.", "Close-Range Mobile Lifeform"),
190: ("Where does the power Tetoka steals from creatures go? The answer becomes clear when you face Gangaganga. Punch it or kick it, it doesn't budge. All power gathered here.", "Everything Is Here"),
191: ("Bridora is the form born when Adora seals all its special abilities inside and evolves purely for combat ability. Before its ferocious attack power, you may feel special abilities are no longer needed.", "Pure, Ferocious Combat Power"),
192: ("A terrifying lifeform that drains others' life to make it its own. The fear of meeting Farena is easy to imagine, but don't forget humans also feed on other life...", "Life as Food, and Sword"),
193: ("The heavenly maiden who governs the cycle of life, death, and rebirth, Sophias. Filled with the spirit of love, she was granted the power of 'Rebirth' from heaven. The forbidden power to return a wounded fighter to the state before it acted...", "Goddess of Life"),
194: ("Heatron, an envoy from the peace-loving cosmos. He dislikes wearing weapons or armor and always faces enemies with only his body. If you heal his body, he will surely respond to that kindness.", "Envoy from Space"),
196: ("One who was once human, cursed with evil magic and revived as an undead. Its soulless body, even if struck down once, rises again to attack. A truly troublesome foe.", "Living Corpse"),
200: ("A hair-raising monster that revived an evil demon as an undead. Its skill 'Final Scream' packs all remaining power into one blow and aims to take the foe with it as it collapses. Utterly vicious.", "Deathbed Strike"),
201: ("A fighting weapon made by the ancients. Its superhuman combat ability can kick an opponent down instantly. Don't let your guard down just because it carries no weapon. Be very careful when fighting them.", "Ancient Warrior"),
203: ("The ancients sought to further strengthen Spartas and finally succeeded in releasing all its power. But that release caused Spartas to rampage, and the ancient civilization of 12,000 years vanished.", "Show Your True Power"),
204: ("When your Master and your opponent's differ, this card's effect is maximized. After using a skill, swap with this card and you can use the opponent's skills too. That means temporarily 6 skills...?", "Take the Enemy's Skill"),
205: ("An abominable curse from the vengeful spirits of countless monsters defeated in battle. When the cursed one vanishes, the curse possesses the Master and inflicts a fatal wound.", "Pursues the Master Too"),
206: ("Arappopple can sacrifice its own life to bring wealth and prosperity to others. It is said to be unimaginable pain, yet he never stops smiling. Others' joy is his supreme happiness.", "Eternal Prosperity"),
207: ("Just one blow... Only those who endure it find a path forward. We should cling more to survival. The goddess of victory never smiles on those who do not.", "One-Time Shield"),
208: ("Any object is said to gain a spirit after long years. Rings of years beyond counting: well over a thousand years old, Orint is no exception. Deep intellect was carved into its trunk along with its rings, and a will was born.", "Great Rings of Time"),
209: ("A card that instantly swaps monsters in your hand and on the field. Returning a monster to your hand unharmed is nice, but note it also lets you summon a monster without preparation time.", "Before You're Gone for Good"),
210: ("A group of mysterious cubes made of a metal that doesn't exist in this world. Theories fly: from space, a chemical weapon of an ancient civilization... The truth is unsolved, and researchers never tire.", "Floating Tesseract"),
211: ("A magic weapon excavated from ancient ruins. It was once a guard in a king's castle, but over long years its soul fell away, and now it can barely stand and walk.", "White Magic Weapon"),
213: ("Beyond was proud of its leg strength since childhood. When it grows it becomes this Byogle, and its pride is still its legs. Its kick technique 'Aero Turn' shakes the field.", "Earth-Shaking Kicks"),
214: ("Floating around with lanterns lit, they are wraiths. They can travel between this world and the spirit world and have the terrifying ability to materialize monsters in their place.", "Wraith of the Labyrinth"),
216: ("Clad in a jet-black coat is the infamous gunman Walter. His shots have no wind-up and can't be seen. When you hear the gunshot, what you see is only sky or earth.", "Mad Claw Barrage"),
217: ("Dain strives to be a knight with stubborn honesty. The negative feelings he suppressed during training eroded him unnoticed. That turned him into a demon who kills swordmasters just to test his skill.", "Cursed Heavy Knight"),
220: ("Innocent yet possessing a charm that bewilders. A slightly grown-up little-devil look: Noire. Once you know her charm, is Rouge a bit lacking?", "Idol of Darkness"),
223: ("A subspecies of Takokke, living in small numbers deep in the ocean. Very capricious, even skilled Masters find it hard to tame.", "That Evolved Guy"),
226: ("Death Sheep's fearsome ability, 'Seal.' It can seal the skill of the monster in front of it. For a bird, it's like having both wings plucked. Be very careful when facing it.", "Black Magic Weapon"),
228: ("Flying dragon Rolo can attack distant foes only once. After Rolo is gone, Ash appears to be just a small boy. But look in his eyes and you'll see he is already a first-class warrior.", "Young Dragon Tamer"),
230: (None, "Young Dragon Tamer"),
232: ("Gungnir is the name of a spear. Only those who have mastered the spear's secrets since ancient times and excel in virtue are granted the name of the divine spear Gungnir by the gods. The one who holds it equals a thousand knights.", "Old Warrior of the Gale"),
}

for n, (bat, alias) in CARDS.items():
    key = f"card_info_{n:03d}"
    body = []
    if bat is not None:
        body.append(f"=== c_bat_hlp_{n:03d}\n" + textwrap.fill(bat, 24))
    body.append(f"=== c_alias_hlp_{n:03d}\n" + textwrap.fill(alias, 24))
    with open(f"translations/en/{key}.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write("\n\n".join(body) + "\n")
print(f"wrote {len(CARDS)} card files")
