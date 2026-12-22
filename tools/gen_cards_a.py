import os, textwrap

CARDS = {
0: ("Far Side", "Far Side"),
1: ("Stands on the field as the player's avatar in Jr. Rule battles. Protected by a shield that reduces incoming power by 2.", "Master"),
2: ("Stands on the field as the player's avatar and can use these actions: Attack, Berserk Power, Kamaitachi, Earth's Wrath.", "Black Master"),
3: ("Stands on the field as the player's avatar and can use these actions: Attack, Wake Up, Iron Shield, Healing.", "White Master"),
4: ("Stands on the field as the player's avatar and can use these actions: Attack, Rotation, Dragon Shield, Healing.", "Wonder Master"),
5: ("Stands on the field as the player's avatar and can use these actions: Attack, Rotation, Dragon Shield, Draw 5.", "Wonder Master"),
6: ("Stands on the field as the player's avatar and can use these actions: Attack, Rotation, Dragon Shield, Wake Up.", "Wonder Master"),
7: ("Stands on the field as the player's avatar and can use these actions: Attack, Rotation, Dragon Shield, Re-Shuffle.", "Wonder Master"),
8: ("Stands on the field as the player's avatar and can use these actions: Attack, Binding, Healing, Return.", "Great Master"),
9: ("Stands on the field as the player's avatar and can use these actions: Attack, Binding, Kamaitachi, Refresh.", "Great Master"),
10: ("Stands on the field as the player's avatar and can use these actions: Attack, Binding, Crystal Wall, Skill Seal.", "Great Master"),
11: ("Stands on the field as the player's avatar and can use these actions: Attack, Binding, Double Shield, Temptation.", "Great Master"),
12: ("A sea creature that has lived with and been loved by humans since ancient times. Its friendly, cute looks make people let their guard down, but its power is in no way inferior to other monsters.", "Everyone's Mascot"),
14: ("The king who rules over the 8 million Manatot of the world. He shows himself to humans only on the night of a full moon, but once you see his divine form, you will be charmed and forget yourself.", "King of the Manatot"),
15: ("Feared as the \"Devil of the Sea.\" Its jet-black ranged attack, \"Dark Breath,\" is one threat, but the true terror is its seemingly infinite HP.", "Devil of the Sea"),
18: ("It is said that a candy machine full of sweets, cherished for 30 years, gains life and becomes a Popple. It follows candy-loving children around, but is harmless.", "Loves Candy!"),
20: ("Rarely, a Popple is born with mysterious power. That is Lagapopple. Eternal prosperity comes to the land where he appears, and those who live with him gain vast wealth.", "Sweets Fairy"),
21: ("A humanoid combat weapon developed for local warfare. The Smart Beam mounted in its chest boasts terrifying piercing power. Codename: El Sol. Please experience its combat ability for yourself.", "Terrifying Piercing Power"),
23: ("A sea monster feared alongside Geira. The headbutt launched from its special helmet has immense power and breaks any defense. When it grows, its HP increases as well.", "Hard Head, Soft Body"),
25: ("A bomb monster that knows no fear. Its fighting instinct is so strong it will sacrifice itself. But it is no reckless charger: it also has the calm to watch the battle from one step back before attacking.", "Fearless Berserker"),
27: ("Only Bomzo, who has devoted himself to battle without regard for his own sacrifice, earns the title of \"King.\" When he unleashes his immense attack power... it is when he leaves this world...", "Infinite Explosive Power"),
28: ("His deadly iai slash is a divine-speed technique so fast that the victim doesn't even notice being cut. When the forbidden belt wrapped around his body comes off, he shows his true form...", "Godspeed Swordplay"),
30: ("Jinzammaru's maddened form, all his power released after he offered his soul to the cursed blade Kugazan. The sword pressure from its tip makes anyone near feel as if their soul is being carved.", "Asura of the Great Blade"),
31: ("A merciless warrior who hides in darkness and lives by assassination. No emotion can be read from his mask. He simply does his job quietly, then vanishes without a sound.", "Assassin of Darkness"),
33: ("Jares dwells in the northern forests and is revered as a guardian by forest creatures. No one who harms the forest has ever seen him, because they are shot before they can.", "Guardian of Greenery"),
35: ("Jaret's bow is the divine bow Exelion. Its \"Shine Arrow\" is a shaft of light that pierces all things. If you see a shooting star from earth to sky... Jaret may be there.", "Peerless Archer"),
36: ("A high-mobility gyro machine equipped with twin-blade Exbrede. Its agile movement lets it act twice per turn. Its hit-and-run attacks should achieve amazing results.", "Hit & Away"),
38: ("A high-performance gyro mobile carrying three Heat Blades. It keeps the two-actions-per-turn trait while gaining more attack power, so it should handle even hard missions with ease.", "Surprise Strike"),
39: ("Beyond looks as cute as a pet, but never warms to people. It is a highly wary wild animal. Any prey entering its range is mercilessly struck by its special \"Aero Shoot.\"", "Pink Hunter"),
41: ("The Card Hero world's top idol monster. So cute you want to protect her. But if you stare too long, her passionate gaze will pierce your heart! L-O-V-E! Lovely Rouge!!", "No. 1 Idol"),
44: ("In close combat he strikes with his iron staff; at range he finishes foes with magic. Cold and ruthless, he sometimes shows mercy even to enemies. That may be his own way of life.", "Fighting Cleric"),
45: ("Yanbaru lives on the southern islands. Gentle and friendly, but in a pinch it bravely faces enemies with \"Wild Claw,\" a dive using its full body weight.", "Whirlwind from the South"),
47: ("Gantas is a machine lifeform covered in titanium alloy, equipped with a bazooka launcher. Underestimate it as too heavy to move, and you'll suddenly be raided from long range.", "Living Heavy Tank"),
49: ("The Mega Buster cannon on its back can easily destroy any armor. Once within its range, there is no escape. Charging in at once may be the only counter.", "Heavily Armed Lifeform"),
50: ("Behind his cool expression hides a hot sense of justice. When his favorite twin pistols fire... even his targets may be captivated by his brilliant technique.", "Blue Sniper"),
51: ("Though you wouldn't guess from its small body, it has amazing stamina and can travel hundreds of kilometers a day. Its long-range attack uses that ability to appear before the enemy and pierce them in one blow.", "Thrust from the Depths"),
54: ("Hunter Zeke has sent many monsters to their graves with an ancestral boomerang. The boomerang is nearly as tall as he is, and can easily take off even an elephant's head.", "Masked Hunter"),
55: ("A mysterious holy stone said to have been worn by an angel's corpse that gave its life to shield a soldier from enemy fire long ago. It has the power to heal the wounded.", "Angel's Holy Stone"),
56: ("An iron shield bearing a hawk crest. It is the basis of all defensive magic. When you learn the weight of the 1 power it reduces, you take the next step as a Card Master.", "Basics of Defense"),
57: ("A strong enemy is a great disadvantage. This magic steals that attack power. Breaking the enemy's spirit and gaining the upper hand is the very basics of battle.", "Weakening Magic"),
58: ("It takes time for a monster's soul to dwell in a card and for life to be breathed into it. If that time could be changed to an instant... Awaken! The time has come...", "Speed and Surprise"),
59: ("Use it when your hand is terrible. But remember, this card can also be used by your opponent. If you can handle that, you're an advanced battler. Note the card count doesn't change.", "Turn the Tide"),
}

os.makedirs("translations/en", exist_ok=True)
for n, (bat, alias) in CARDS.items():
    key = f"card_info_{n:03d}"
    body = []
    body.append(f"=== c_bat_hlp_{n:03d}\n" + textwrap.fill(bat, 24))
    body.append(f"=== c_alias_hlp_{n:03d}\n" + textwrap.fill(alias, 24))
    with open(f"translations/en/{key}.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write("\n\n".join(body) + "\n")
print(f"wrote {len(CARDS)} card files")
