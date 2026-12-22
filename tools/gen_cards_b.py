import os, textwrap

CARDS = {
60: ("More cards in hand greatly widens your strategic options. No matter how much HP or how many stones you have, they won't always let you defeat the enemy. Use this card's power to call a trump card into your hand.", "Hand Size = Options"),
61: ("Up or down is a gamble. Up is good, down is trouble...!? The depth of not even being able to call a drop bad luck... That is this card's real charm.", "Lucky Reversal?"),
62: ("Magic with the \"double-edged sword\" effect of raising attack power in exchange for life. The more you know the value of life, the more you understand the worth of the boost and the weight of that one strike.", "Double-Edged Sword"),
63: ("Calls thunderclouds to the sky and drops a lethal bolt. There is no escape... A deadly magic card. Perhaps because of its power, it has become one of the hardest cards to obtain.", "Strike from the Sky"),
64: ("Focusing your mind sharpens your abilities dramatically, but that is extremely difficult. However, this magic can raise that potential instantly and unconsciously...", "Sword of the Overlord"),
65: ("A thought-form in a child's shape. It lingers in this world with a strong regret, but cannot remember why. Only that \"feeling\" takes the \"form\" of cursing whoever attacks it.", "Thought-Form of Death"),
67: ("Yoshino is the aggregate of countless thoughts in this world. These thoughts find peace by taking form. Anyone who interferes is said to suffer an indescribable curse.", "Haunting Revenge"),
68: ("Roughy seems to wag his tail to the right when happy. But people only ever seem to see him wagging. Perhaps for Roughy, the world is full of happy things.", "Loves Bones."),
70: ("Its divine mane makes it known as the legendary sacred beast that guards the Master. Its sturdy fangs and sharp claws send most enemies to their graves in one blow. Its flaming breath reaches distant foes.", "Crimson Flame, Fierce Claws"),
71: ("Loves sparkling, pretty things. Especially transparent, smooth stones!! Doesn't care if they belong to others! Take what you want! 'Cause you want it!!", "I Want Two of Those"),
73: ("Some call it the symbol of the \"God of Power.\" Others say it is just a wooden doll. Its true nature is Tetoka. Those who see its mysterious dance lose their strength and collapse for days.", "Wielder of \"Power\""),
75: ("Never chase Tetoka if it runs away, for Donga Donga may be beyond. It steals power from living things and gives it to others. It is the distributor of power throughout all creation.", "Distributor of Power"),
76: ("A super-ancient weapon said to have been made by an ancient people. Its Heaven's Door, which erases the enemy before it in an instant, is very powerful, but it was originally a technique for communicating with the dead.", "Beyond Time and Space"),
78: ("A young ice dragon. At the tip of its beautifully shining tail, wrapped in crystal scales, is a lump as hard as diamond, and it attacks with that lump. Its White Breath freezes enemies instantly.", "Ice Dragon, Young"),
80: ("An adult ice dragon. Its \"Cold Breath\" is a silver wave that freezes everything. People think they live in glacier regions, but that's wrong. Where Coldra is becomes a glacier region.", "Silver Wave"),
81: ("The happy-go-lucky Fool always tries to entertain everyone, but somehow makes people angry. He doesn't mind much, which seems to be another reason people get angrier.", "Fool's Round Dance"),
83: ("A disc weapon with 16 blades built into its body. Its Omega Beam, fired after absorbing 2 stones, can reliably damage any opponent, no matter how thick their shield.", "Unblockable Beam"),
85: ("The emperor of night who lives through eternity, Count Blood. He basically fights to satisfy his hunger. That is why he leaves the battlefield when full. If his blood donor is not a woman, he looks a little displeased.", "Emperor of Night"),
86: ("Look at the flower bed in the garden. Has something increased beyond what you planted? A Barbas may be hiding among them. Even if Barbas looks exhausted, it soon revives as Puff. Don't let your guard down.", "Waiting to Bloom"),
88: ("Barbas, who seemed to fall once, revives as Puff. Despite being oppressed in Barbas form, Puff is filled with love and even has the skill to evolve other creatures.", "A Moment of Life's Brilliance"),
90: ("Raise the unlovable Barbas with care, and it changes form and grows into Fleur. Fleur has the power to evolve creatures. For a creature that reaches the peak of evolution... a dreadful fate of disappearance awaits.", "Spirit of Evolution"),
91: ("A phantom animal said to be touchable only by pure-hearted maidens. Its awakening horn on its forehead can wake any monster instantly with a single jab.", "Awakening Horn"),
93: ("A girl said to have had holy power to ward off evil since birth. All magic effects vanish from those she touches. She looks cute, but evil spirits supposedly fear her more than dragons.", "Anti-Magic"),
95: ("Opus manipulates space and toys with opponents. One theory says it is a combat weapon from the future, but the truth is unclear. Deal with it early when it appears as an enemy.", "Space Weapon"),
96: ("The mermaid's beautiful singing once lured many sailors and sank many ships, it is said. But her song is a song of life that heals and cherishes the wounded... Tonight too, her beautiful voice resounds toward the sky.", "Healing Song"),
98: ("A vacuum that suddenly forms in the air. That is Kamaitachi. This card lets you create it by your own will. Depending on how you use it, you can overcome even a desperate pinch.", "Slashing Gale"),
99: ("When you're about to fall, don't forget there is a way to escape. Flee far before the enemy defeats you and gains power. Run... toward the light.", "Retreat Is the Shortcut"),
100: ("The stone is the source of all our power. This is the dreamlike magic that can increase those stones. One more is happiness. Two more is even more happiness. ...And if none...", "Stone Replenishment"),
101: ("This magic materializes a mage's \"will\" as threads and seals a monster's skill. Sealing a skill means making that monster powerless. A terrifying card.", "Sealing Thread"),
102: ("People tend to think this card only works on enemies with high attack power, but when you realize the true meaning of making anything 2 power... you will grasp this card's essence.", "Offense and Defense"),
103: ("Summons a demon servant to lower a monster's level by 1. Instantly returning an opponent's carefully raised monster to its original form is truly worthy of the name \"demon.\"", "Super Card Killer"),
104: ("Our mother earth is wide and gentle. But once her anger is touched, mountains crumble, seas rage, winds howl, and thunder roars. Before nature's threat there is no friend or foe. We can only know our own helplessness.", "Nature's Threat"),
105: ("Space magic that distorts space and instantly swaps the positions of two objects. It is often used to disrupt enemy formations, but skilled battlers have already found many other possibilities.", "Formation Chaos and Recovery"),
106: ("Give yourself to the wind that blows at dusk. You should feel all shackles leaving your body. Troublesome shields and curses... friend and foe alike, all blown away...", "Removes All Magic"),
107: ("The holy light brought from the heavens has the power to restore the life of any creature. It is a fleeting light, but when crisis approaches, you will surely realize... this is what you were seeking.", "Blessing from Heaven"),
108: ("Magic that draws out the ability to focus the opponent's attention on you by taunting them. The effect lasts only a moment, but that moment often decides victory.", "Connoisseur Card No. 1"),
109: ("When the holy bell rings, a miracle happens... See with your own eyes what kind of miracle... I heartily congratulate you on obtaining this card, the dream of every battler...", "Ultimate Rare Card!"),
110: ("Din, a child of the thunder spirits, came to this world from the distant spirit realm. The lightning Din drops is devastating, but being immature, it cannot hold back and hurts itself too.", "Drum That Calls Thunderclouds"),
111: ("A crimson warrior who lost a war with the gods and was transformed into a beast. A seal mark floats on his body. Anyone who touches his horns is burned not only in body but in heart by crimson hellfire, falling into temporary madness.", "Beast That Never Retreats"),
112: ("Zess, the legendary warrior called the strongest of the beastfolk. He is well over 200 years old, but his fighting instinct never fades. Yet his body has long rotted and cannot withstand even a slight impact.", "Legend Revived"),
113: ("A heavy cavalry unit with both high mobility and attack power. But the civilization that made it is gone, so maintenance is impossible. It has lost its head and cannot aim... yet it keeps advancing.", "Wandering Heavy Cavalry"),
116: ("The key to the right wing that guards the Master. It is capable enough alone, but its true worth shows when Leon is on the left wing. Together they can deal amazing damage to the enemy Master.", "Right Wing Guardian"),
118: ("The key to the left wing that guards the Master. It prefers fighting in combination with Raon on the right wing over fighting alone. The destructive power of their two-man \"Drill Break\" is beyond description.", "Left Wing Guardian"),
}

for n, (bat, alias) in CARDS.items():
    key = f"card_info_{n:03d}"
    body = [f"=== c_bat_hlp_{n:03d}\n" + textwrap.fill(bat, 24),
            f"=== c_alias_hlp_{n:03d}\n" + textwrap.fill(alias, 24)]
    with open(f"translations/en/{key}.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write("\n\n".join(body) + "\n")
print(f"wrote {len(CARDS)} card files")
