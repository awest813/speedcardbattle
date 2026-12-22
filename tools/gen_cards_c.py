import textwrap

CARDS = {
120: ("An extremely ferocious stag beetle that has lived deep in the forest since ancient times. Its size and looks far exceed insects, and its two savagely developed blades can defeat ordinary monsters in one blow.", "Blades Without Peer"),
122: ("The queen, mother of all Donomantis, becomes a pupa once every few thousand years and awakens as Messiah. The dust dancing from her wings is said to be her tears, and any wound it touches heals instantly.", "Queen of a Thousand Years"),
123: ("A guard mech built to protect an amusement facility. It uses its prized spring legs to counterattack. But the counterattack is not accurate: it blindly strikes whatever is in front of it. There is room for improvement.", "Counterattack Target Irrelevant"),
124: ("One who devoted everything to the sword, honed skill, and honored chivalry... The ultimate title given only to those who reach the summit of mind, technique, and body... That is \"True Hero\" ~Brave Star~.", "Brave Star"),
127: ("A bipedal fungal lifeform. Its growth is tremendous, and once its mycelium spreads, removal is difficult. Its unique shape makes it seem highly toxic, but depending on the breeding environment, it is said to grow into a beneficial mushroom.", "A Stroll in the Woods"),
129: ("An artillery combat unit equipped with a long-range rail cannon. Using its performance well can turn a difficult battle amazingly in your favor. A unit we'd love to mass-produce.", "88mm Anti-Aircraft Gun"),
131: ("Mud from a mire given life by magic. It has the trait of absorbing ally monsters into its body to power them up. Pursuit is very difficult, because it turns back into mud and retreats to the rear instantly.", "Dancing Mud"),
132: ("Those who have much can only be gazed at with envy by those who don't... that's the way of the world. The magic that grants the wishes of the have-nots is Lostone. I pray this card never becomes a seed of conflict.", "The Stone That Never Returns"),
133: ("If only you had the power to get the card you want... This card grants that wish. It discerns Front, Back, Magic, and Super by insight, and adds the chosen one to your hand.", "Now, That Card"),
134: ("Attack magic that releases the energy in a stone to cause a small explosion in the air. Usable in every battle situation, but only those who use it only when truly needed deserve to be called top battlers.", "Reliable 1-Power Shock"),
135: ("The power dwelling in this card gives you insight to see through upcoming cards. Moreover, you can freely control and reorder those cards. Don't forget it works on the opponent too.", "Check the Future"),
136: ("Truly mad flames. Their destructive power is immeasurable, and sometimes fire spreads to the area around the impact. Depending on where you attack, you may also become prey to the flames. Be prepared.", "Spreading Pillar of Fire"),
137: ("Let's dance together. Sing with me. Forget battle and share a dreamlike moment together. If you refuse my invitation, I will simply vanish alone. That is fine too. That too...", "If You Leave, Together..."),
138: ("A steel shield bearing a lion crest. Halves damage taken, so you feel its effect most when hit by a big attack. It has the highest defense of all shields.", "Highest Defense Shield"),
139: ("Rotation spins the whole field, friend and foe alike, spreading chaos. When using it, predict the positions after rotation in your head.", "Invited Chaos"),
140: ("A capricious goddess protects you from enemy attacks. But because she is capricious, sometimes she won't. Still, when you receive her blessing, you will surely feel her presence...", "Perfect Defense If Lucky"),
141: ("The great shaman Shamula, all mystery. The smoke from the soul-censer in her hand distorts creatures' spatial awareness, leaving them in a different place when they notice. This phenomenon later came to be called teleportation...", "Human or Demon?"),
142: ("The young form of the legendary fire dragon Agito. Its body is still small and frail, but it strikes back at anyone who confronts it, no matter how powerful. Its stance shows the battle talent of the fire dragon clan.", "Scion of the Fire Dragon"),
144: ("A legendary dragon that has protected this star since long before humanity was born. Proud of the oldest history and foremost combat ability among dragons, its deadly flame \"Mekido Flame\" can deeply wound even a god.", "Dragon of Myth"),
146: ("Gount, drifting through graveyards in the dark of night, was long believed to be the soul of a dead person with regrets. But in truth it is a ghost that eats the souls of the dead. Anyone who tries to destroy them is cursed, it is said.", "Wandering Spirit of the Graveyard"),
148: ("The unknown creature Unknown. There are many theories about its ecology. It seems confirmed that people have sighted it since before the common era. Some books even say \"may mutate into the final form of evolution.\"", "Possibility of Evolution"),
150: ("A Master infused with her energy becomes temporarily hyped and gains attack power. Male Masters whisper that once you receive this technique, you can't live without her anymore.", "Enhanced Android"),
152: ("Sigma, the living battle god. His iron fists easily break any shield. Normally he binds his own limbs with restraints to seal his power, but that is a sign of his iron will never to spill needless blood.", "Battle God, Lion's Roar"),
155: ("Called a demon in the West and a yokai in Japan, Lobun. It not only steals the opponent's stones, but at max LV, using its skill makes it vanish from the field: a troublesome monster.", "Stones Are Its Staple Food"),
156: ("Pigmy is a mischief-loving fairy who hides toys and steals sweets, and only children with pure hearts can see her. When irritated, she throws hidden burst balls from both hands.", "Loves Mischief"),
158: ("Everything born into this world has a true name given by God. The Book of True Names records them... When he chants a name written there, that being takes damage equal to its own power.", "Purple-Robed Mage"),
159: ("Being able to refresh your hand can be a great salvation. But at first you don't know what you need and what you don't. Use this card when you can discern that.", "Deck Compression and Hand Refresh"),
160: ("A giant Dark Hole suddenly appears in the air and attacks monsters. Stay and you'll be swallowed by the vortex. The only way to escape is to leave that spot.", "Dark Magnetic Field"),
161: ("A sudden ominous dark cloud drops deadly black rain. Dark rain falls equally on friend and foe... Only those unafraid of being hurt themselves will know this card's true value.", "Indiscriminate Disaster"),
162: ("Curse magic that casts a curse on a monster's shadow and binds it to the ground. A being trapped by this curse cannot flee, nor even be allowed to vanish.", "Inescapable Fear"),
163: ("Forced-return magic that sends one monster in preparation back to the bottom of the deck. If the returned card was the opponent's trump, the mental damage to them will be immense.", "None Shall Sleep"),
164: ("Using this card when the enemy has few stones left is as good as sealing their skill. Its cost of just 1 stone is also attractive. Never use it pointlessly.", "No Need to Seal"),
165: ("A shield bearing a dragon face, it has a will of its own and counterattacks anyone who attacks it. An excellent shield with both defensive and offensive ability.", "Shield That Strikes Back"),
166: ("Raise this card to the sky, and a pure stream of water pours from the heavens, cleansing body and mind. Feel the evil magic placed on you washed away and all bindings released...", "Begone, Evil Curse"),
167: ("Qi, the ancient Chinese concept. A sorcery that raises that qi to its maximum. Using it temporarily raises both attack and defense.", "Small Trump Card"),
168: ("A cruel card that sacrifices an ally, but cold ruthlessness in choosing any means to win is sometimes necessary. Never forget gratitude to the monster that risks its life to protect the Master.", "If the Sacrifice Is the Enemy"),
169: ("A terrifying card that transforms whoever is reflected in its mirror into a completely different creature. Fitting the name Phantom, its very existence is a 'phantom,' and its rarity is high.", "Turn Headwind into Tailwind"),
170: ("A divine beast warrior clad in a halo. Its form with two pairs of wings spread is utterly divine. Its dive from high altitude uses flight to attack from every angle with no blind spots. Before absolute power... all turns to ash.", "Ruler of the Sky"),
172: ("A beautiful swordswoman with a calm side, opposite her passionate swordplay unleashed from a body in a pure white dress. Giving her right to level up to another makes her look like a saint devoted to God.", "Pure White Swordswoman"),
173: ("Born from raging hellfire, wrapped in dazzling light, it burns anyone who touches it without mercy. People are captivated by its divine, heaven-soaring form.", "Flame That Burns Even Me"),
175: ("A card that lets you literally attack any spot you like. Note, however, that targets are only monsters. It cannot attack the Master. So if you turn that against them...?", "Never Misses Its Mark"),
176: ("This chain firmly binds an ally monster and an enemy monster together. Then, if either is hurt, the other takes the same damage. Truly a chain of death.", "Curse Another, Dig Two Graves"),
177: ("Two shields bearing beautiful snake designs. One holds divine power in the right eye, the other in the left, and together they provide an iron wall of defense. Their worth shows when you have many monsters to protect.", "Iron Shield Protecting Two"),
178: ("The graveyard of monsters defeated and buried in battle. From that graveyard, groans are heard night after night. Those with regrets on the battlefield try to revive. Now call them forth... to fight together again.", "Souls Returning to Battle"),
179: ("The elder sister of two who inherit 4000 years of assassination martial arts, Fuyo. She is calm and gentle. Her skill Twin Flower Sword splits into yin and yang forms; when both align, it becomes a terrifying assassination weapon with infinite range.", "I'm Fuyo, the Big Sister!"),
}

for n, (bat, alias) in CARDS.items():
    key = f"card_info_{n:03d}"
    body = [f"=== c_bat_hlp_{n:03d}\n" + textwrap.fill(bat, 24),
            f"=== c_alias_hlp_{n:03d}\n" + textwrap.fill(alias, 24)]
    with open(f"translations/en/{key}.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write("\n\n".join(body) + "\n")
print(f"wrote {len(CARDS)} card files")
