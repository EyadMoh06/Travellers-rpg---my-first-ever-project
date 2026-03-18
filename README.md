# ⚔️ Traveller — A Text-Based RPG

**Traveller** is a text-based RPG built entirely in Python, written by hand from scratch as a solo project. You play as a wandering adventurer traveling across a fantasy world, making choices, fighting monsters, and carving your own story — all through your terminal.

---

## 📖 The Story Behind It

This was my **first real project**, built in **2023** when I was 16, under a hard deadline with exactly one month to finish it.

Every single line — the combat system, the branching story, the stat logic, the loading bar — was written manually. No AI assistance (well... *almost* none — one small part of the fight function might have had a tiny bit of with the help of chatgpt, but everything else is pure handcrafted chaos). The names are borrowed from Genshin Impact because I was 16 and had priorities.

I was told to clean my code. Many times. I learned what PEP 8 was the hard way.

This project is where I truly learned what it means to actually *build* something.

---

## 🎮 Features

- 🧙 **Full character creation** — choose your name, race, gender, and class, each affecting your starting stats
- ⚔️ **Stat-based combat system** — Strength, Agility, Dexterity, Intelligence, Wisdom, and HP all play a role
- 🎲 **Critical hits & dodge mechanics** — randomized combat with Dexterity-based crit chances and Agility-based dodging
- 🗺️ **4 unique towns to explore** — Ignis, Aqua, Terra, and Anemos, with a randomly assigned starting town each run
- 👾 **Three tiers of enemies** — Normal monsters (Goblins, Slimes, Dark Mages...), Strong monsters (Vampire, Oni, Griffin...), and Legendary creatures (Dragon, Hydra, Phoenix...)
- 🎒 **Inventory system** — collect items that unlock hidden events and story branches
- 🎭 **Randomized events** — no two runs play out exactly the same
- 💀 **Multiple endings** — win or lose, your choices shape how your story ends
- ❤️ **Lives system** — you get 3 hearts; lose them all and it's game over
- 🏆 **Score tracking** — your decisions and combat performance earn (or cost) you points
- 🖥️ **Styled terminal output** — colored text via `colorama` and ASCII title art via `pyfiglet`
- ⏳ **Animated loading screen** — a proper ASCII progress bar that actually loads

---

## 🛠️ Built With

| Tool | Purpose |
|------|---------|
| `Python` | The entire game |
| `colorama` | Colored terminal text |
| `pyfiglet` | ASCII art title screen |
| `random` | Randomized events, combat, and encounters |
| `time` | Pacing, delays, and the loading animation |

---

## 🚀 How to Run

**1. Clone the repo**
```bash
git clone https://github.com/your-username/traveller-rpg.git
cd traveller-rpg
```

**2. Install the dependencies**
```bash
pip install colorama pyfiglet
```

**3. Run the game**
```bash
python Traveller.py
```

> ⚠️ Best experienced in a terminal that supports ANSI colors (any modern terminal on Windows, Mac, or Linux works fine).

---

## 🧩 How to Play

- When the game starts, press **Enter** to begin
- Follow the story prompts and **enter the number** matching your choice
- Manage your stats wisely — your class and race affect your combat performance
- Explore towns, collect items, and survive long enough to face the final disaster
- Your score is tracked throughout — the better your decisions and combat, the higher it goes

---

## 📂 Project Structure

```
traveller-rpg/
│
├── Traveller.py      # The entire game (yes, all of it)
├── required_Libraries.txt    # Dependencies (colorama, pyfiglet)
└── README.md           # You are here
```

---

## 🔍 What I Learned Building This

- How to structure a large program using functions (before I even knew what classes were)
- Using `global` variables to share state across functions *(and why that's not ideal — I know now)*
- Designing randomized systems with Python's `random` module
- Working with third-party libraries for the first time
- Terminal styling and animations
- **PEP 8.** Painfully. Repeatedly.

---

## 🗒️ Honest Notes

- The code uses a lot of global variables — at the time it was the only way I knew how to share state. A future version would use a `Player` class
- Some variable names have typos baked in (`bouns_Strengh`, `damege_taken`) — they worked, so I didn't touch them. Classic
- There are commented-out lists for planned features (weapon tiers, dark summons) that never made it in before the deadline
- The Genshin character names are staying cause i was actully a bit lazy to choose my own names, changable later

---

<p align="center"><i>Built with Python, stubbornness, and a deadline breathing down my neck. ⚔️</i></p>
