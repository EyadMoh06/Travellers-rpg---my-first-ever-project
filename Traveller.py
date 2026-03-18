# this game took a whole month from me to work in
# if the game didnt work make sure that you install all the library
# if the game didnt work the issue is from your device
# importing the libraries I will work with
# i am very pleased that you liked the game
# this is the final version, and i am so tiered so please just confirm it
# so i tried my best to fix the manually

import time  # to make some time between printing

import random  # to randomize the game

import colorama  # to color the text

from pyfiglet import figlet_format  # just for the intro of the game

from colorama import Fore, Back, Style

colorama.init(autoreset=True)

# the player stats
# main stats
player_Name = ""
player_race = ""
player_gender = ""
player_class = ""
Starting_Town = ""
player_weapon = ""
player_money = 0
cost_money = 0
player_Hearts = 3
player_points = 0
player_inventory = []
# sup stats
# Health
player_Health = 0
bouns_Health = 0
total_Health = player_Health + bouns_Health
# Strengh
player_Strengh = 0
bouns_Strengh = 0
total_Strengh = player_Strengh + bouns_Strengh
# Agility
player_Agility = 0
bouns_Agility = 0
total_Agility = player_Agility + bouns_Agility
# Intelligence
player_Intelligence = 0
bouns_Intelligence = 0
total_Intelligence = player_Intelligence + bouns_Intelligence
# Dexterity
player_Dexterity = 0
bouns_Dexterity = 0
total_Dexterity = player_Dexterity + bouns_Dexterity
# wisdom
player_Wisdom = 0
bouns_Wisdom = 0
total_Wisdom = player_Wisdom + bouns_Wisdom


# showing the player stats where ever i want
def show_stats():
    global total_Health
    global total_Strengh
    global total_Agility
    global total_Dexterity
    global total_Intelligence
    global total_Wisdom
    total_Health = player_Health + bouns_Health
    total_Strengh = player_Strengh + bouns_Strengh
    total_Agility = player_Agility + bouns_Agility
    total_Dexterity = player_Dexterity + bouns_Dexterity
    total_Intelligence = player_Intelligence + bouns_Intelligence
    total_Wisdom = player_Wisdom + bouns_Wisdom
    print("[your stats]")
    print(Fore.WHITE + Style.BRIGHT + f"[strengh:{total_Strengh}]")
    print(Fore.WHITE + Style.BRIGHT + f"[agility:{total_Agility}]")
    print(Fore.WHITE + Style.BRIGHT + f"[dexterity:{total_Dexterity}]")
    print(Fore.WHITE + Style.BRIGHT + f"[intelligence:{total_Intelligence}]")
    print(Fore.WHITE + Style.BRIGHT + f"[wisdom:{total_Wisdom}]")
    print(Fore.WHITE + Style.BRIGHT + f"[hp:{total_Health}]")
    print(Fore.WHITE + Style.BRIGHT + f"[money:{player_money}")
    print(Fore.WHITE + Style.BRIGHT + f"[hearts:{player_Hearts}]")


# i am so lazy to tell the player his money every second in the game ;)
def money():
    print(Fore.WHITE + Style.BRIGHT + f"your money:{player_money}")


# this is for making the fights more intersting
# this to make the player give a critical hit
Critical_damage = player_Strengh * 2
Critical_damage_info = False
Real_Damege = 0
Critical_rate = random.randrange(200)


def crit_rate():
    global Critical_damage_info
    global Critical_rate
    global total_Dexterity
    global Real_Damege
    global Critical_damage
    global total_Strengh
    total_Strengh = player_Strengh + bouns_Strengh
    total_Dexterity = player_Dexterity + bouns_Dexterity
    if Critical_rate <= total_Dexterity:
        Critical_damage_info = True
        Real_Damege = Critical_damage
    elif Critical_rate >= total_Dexterity:
        Critical_damage_info = False
        Real_Damege = total_Strengh


monster_damege = 0
damege_taken = 0
# this to make player dodge the attack


def dodging_attacks():
    global damege_taken
    global monster_damege
    global player_Agility
    dodge_rate = random.randrange(200)
    if dodge_rate <= player_Agility:
        damege_taken = 0
    else:
        damege_taken = monster_damege


# lists for using later
Main_Towns = ["Ignis", "Aqua", "Terra", "Anemos"]
visited_towns = ["Ignis", "Aqua", "Terra", "Anemos"]
Starting_Town = random.choice(visited_towns)
visited_towns.remove(Starting_Town)
Normal_Monster = [
    "Skeleton",
    "Goblin",
    "Cyclop",
    "Zombie",
    "Ghost",
    "Snake",
    "Spider",
    "Slime",
    "Golem",
    "Ghoul",
    "Dark mage",
]
# we are making two lists for monsters, one for single monster
# and the other for waves of monsters
Normal_Monsters = [
    "Skeletons",
    "Goblins",
    "Cyclops",
    "Zombies",
    "Ghosts",
    "Snakes",
    "Spiders",
    "Slimes",
    "Golems",
    "Ghouls",
    "Dark mages",
]
Strong_Monster = ["Vampire", "Oni", "Griffin", "minotaur"]
legend_creatures = ["Dragon", "Phonex", "Nine-Tailed fox", "Hydra"]
# dark_summons = ["Demon","Lich"]
# lists of diffrent weapons in the game
# just to konw, these lists are not for in-game use,
# they just a reminder for me
Main_calsses = ["Fighter", "Archer", "Rouge", "Mage"]
# Fighter_Main_weapons =["sword","axe","spear","guntlet"]
# Rouge_Main_weapons = ["daggers","scythe"]
# Archer_Main_weapons = ["bow","crossbow"]
# Mage_Main_weapons =["wand","Magic-book", "orb"]
Races = ["Human", "Elf", "Dwarf"]
Name_phrases_list = [
    "what a nice name you have!",
    "nice name , adventurer ",
    "what a name!",
    " i wonder what this name means",
]
Name_phrase = random.choice(Name_phrases_list)


# setting the functions for the game
# for making some time betweem printing
def write(script):
    print(script)
    time.sleep(2.3)


# putting a space between events
def cooldown():
    cool = "..."
    for i in range(3):
        for dot in cool:
            print(dot, end="")
            time.sleep(0.5)
        time.sleep(1)
        print("")


# the game intro
def game_intro():
    fonts = ["standard", "larry3d", "catwalk", "bulbhead"]
    random_font = random.choice(fonts)
    print(figlet_format("Traveller", font=random_font))
    write("welcome to '⚔Traveller⚔' game!")
    write("here you can make your choices!")
    write(
        "when ever you make choice in the game ,you \
choose a number representing that choice"
    )
    write("Ready to play?")
    choice = input("'press enter to start the game'")
    write("loading..")
    loading = [
        "▒▒▒▒▒▒▒▒▒▒ 0%",
        "█▒▒▒▒▒▒▒▒▒ 10%",
        "██▒▒▒▒▒▒▒▒ 20%",
        "███▒▒▒▒▒▒▒ 30%",
        "████▒▒▒▒▒▒ 40%",
        "█████▒▒▒▒▒ 50%",
        "██████▒▒▒▒ 60%",
        "███████▒▒▒ 70%",
        "████████▒▒ 80%",
        "█████████▒ 90%",
        "██████████ 100%",
    ]
    for load in loading:
        print(load, end="\r")
        time.sleep(1)
    player_Hearts = 3
    print("")
    write("loading is completed!")
    write("starting the game!")
    cooldown()


# this func
fight_condition = ""
monster_health = 0


def fight():
    global player_Hearts
    global Real_Damege
    global damege_taken
    global total_Strengh
    global bouns_Strengh
    global bouns_Health
    global player_Health
    global total_Health
    global fight_condition
    global monster_health
    total_Health = player_Health + bouns_Health
    total_Strengh = player_Strengh + bouns_Strengh
    fights_health = total_Health
    # Start the fight
    while total_Health > 0 and monster_health > 0:
        # Player attacks
        crit_rate()
        monster_health -= Real_Damege
        # Monster attacks
        dodging_attacks()
        fights_health -= damege_taken
    cooldown()
    # Check who won the fight
    if fights_health > 0 and monster_health <= 0:
        write(Fore.GREEN + "you won the fight!")
        fight_condition = "win"
    else:
        write(Fore.RED + "<you lost the fight!>")
        fight_condition = "lose"


# the stats (total strengh , total health, monster health , monster damege )


# setting your character info
def character_info():
    global Starting_Town
    global player_Name
    global player_Health
    global bouns_Health
    global total_Health
    global player_Strengh
    global bouns_Strengh
    global total_Strengh
    global player_Agility
    global bouns_Agility
    global total_Agility
    global player_Intelligence
    global bouns_Agility
    global total_Agility
    global player_Dexterity
    global bouns_Dexterity
    global total_Dexterity
    global player_Wisdom
    global bouns_Wisdom
    global total_Wisdom
    global player_money
    global cost_money
    global player_points
    write(
        f"{Fore.GREEN}write the name you want to be\
 called during your joureny"
    )
    player_Name = input("my name is:")
    write(Name_phrase)
    write(f"{Fore.GREEN}now choose your character's gender!")
    player_gender_info = input("note: enter a number 1-male  2-femle. ")
    while player_gender_info not in [
        "1",
        "2",
    ]:  # we used a while loop so we make sure its 1 or 2
        print("invalid input! try again!")
        player_gender_info = input("note: enter a number 1-male  2-femle. ")
    if player_gender_info == "1":
        player_gender = "male"
    elif player_gender_info == "2":
        player_gender = "female"
    write(f"{Fore.GREEN}now choose your character's race!")
    write(
        "1- humans --> have high Intelligence, and little bit  \
high dexterity , but thier wisdom is not very high"
    )
    write(
        "2- elfs --> have much wisdom, and  high \
Agility but not much strengh "
    )
    write(
        "3- dwarfs --> thier strengh is massive, but thier \
Intelligence and dexterity is not very high  "
    )
    write(
        f"{Fore.GREEN}Note:choose your character\
 race by writing its number"
    )
    player_race_info = input("my race is : ")
    while player_race_info not in ["1", "2", "3"]:
        print("invalid input! try again!")
        player_race_info = input("my race is : ")
    if player_race_info == "1":
        player_race = "Human"
        player_Health = 25
        player_Strengh = 8
        player_Agility = 7
        player_Intelligence = 10
        player_Dexterity = 9
        player_Wisdom = 7
    elif player_race_info == "2":
        player_race = "Elf"
        player_Health = 30
        player_Strengh = 8
        player_Agility = 9
        player_Intelligence = 6
        player_Dexterity = 8
        player_Wisdom = 10
    elif player_race_info == "3":
        player_race = "Dwarf"
        player_Health = 35
        player_Strengh = 11
        player_Agility = 8
        player_Intelligence = 7
        player_Dexterity = 6
        player_Wisdom = 9


# choosing your class as a player
def choosing_class():
    global player_class
    global player_weapon
    global player_Health
    global player_Strengh
    global player_Agility
    global player_Intelligence
    global player_Dexterity
    global player_Wisdom
    write(
        Style.BRIGHT
        + "Fighter: strong has a variety of weapons  \
that he can use fight in short range "
    )
    write(
        Style.BRIGHT
        + "Archer: fight with long range weapons,\
 high flexibility "
    )
    write(
        Style.BRIGHT
        + "Rouge: fights within the Shadows, \
finishs the fight quickly"
    )
    write(
        Style.BRIGHT
        + "Mage : magic is his strengh, fights \
with the power of the nature "
    )
    print("note:write the number  1-Fighter 2- Archer 3-Rouge 4-Mage")
    Class_Info = input()
    while Class_Info not in ["1", "2", "3", "4"]:
        print("invalid input! try again!")
        print("note:write the number  1-Fighter 2- Archer 3-Rouge 4-Mage")
        Class_Info = input()
    if Class_Info == "1":
        player_class = "Fighter"
        player_weapon = "begginers sword"
        player_Strengh += 2
        player_Wisdom -= 1
    elif Class_Info == "2":
        player_class = "Archer"
        player_weapon = "begginers bow"
        player_Dexterity -= 2
        player_Agility += 1
        player_Strengh += 2
    elif Class_Info == "3":
        player_class = "Rouge"
        player_weapon = "begginers daggers"
        player_Agility += 3
        player_Strengh -= 1
        player_Intelligence += 1
    elif Class_Info == "4":
        player_class = "Mage"
        player_weapon = "begginers wand"
        player_Intelligence += 3
        player_Agility -= 2


# putting your first steps in the game
def intro_game():
    write(
        "Dera is a world full of adventure, \
its full with magical places and mysterious stories"
    )
    write(
        "and it was always a world full of treasures \
and of course strong creatures that guard it "
    )
    write(
        "no wonder that travellers and adventurers \
appered, there is many legendary stories "
    )
    write(
        "but now its time to make \
your own story,"
        + f"{Style.BRIGHT} Traveller"
    )
    write(
        "first you must know few things\
 before you start your journey"
    )
    write("there are three races in Dera")
    write(
        f"{Back.BLACK}{Style.BRIGHT}Humans,\
"
        + f"{Back.BLACK}{Style.BRIGHT}Elfs"
        + " and\
"
        + f"{Back.BLACK}{Style.BRIGHT} Dwarfs"
        + f"{Style.RESET_ALL}{Back.RESET}\
 . all of them live togther in these lands "
    )
    write("and there are main four towns in the continent.")
    write(
        f"{Fore.YELLOW}'Anemos' at the north, "
        + f"{Fore.RED}'Ignis' \
at the east ,"
        + f"{Fore.BLUE} 'Aquas' at the \
south and"
        + f"{Fore.GREEN} 'Terra' at the west "
    )
    write("so your joureny will be huge win for you  ")
    write(
        "either you make your own wonderful story \
or discover the mystries behind this world "
    )
    write("also be careful with your life, you have three hearts")
    write("if you lost them all, its game over")
    write("but always remember")
    write(Back.BLACK + Style.BRIGHT + Fore.RED + "BEWARE OF YOUR ACTIONS")


# now we will make all the possible events that player might encounter
class_phrases = [
    "nice choice",
    "this class is perfect for you",
    "what a great class you choosed",
]
class_Phrase = random.choice(class_phrases)
guild_asking = 0


def asking1():
    while True:
        print("1-what is adventurers badge?")
        print("2-why did you gave me some gold?")
        print("3-*leave the guild*")
        guild_asking_info = input()
        while guild_asking_info not in ["1", "2", "3"]:
            print("invalid input! try again!")
            print("1-what is adventurers badge?")
            print("2-why did you gave me some gold?")
            print("3-*leave the guild*")
            guild_asking_info = input()
        if guild_asking_info == "1":
            write(
                Fore.CYAN
                + "Janna: its something like license, and it\
 make it easier to enter the other towns"
            )
        if guild_asking_info == "2":
            write(
                Fore.CYAN
                + "Janna: the guild gives it to \
every new adventurer\
 to help them in thier journey "
            )
        if guild_asking_info == "3":
            write(
                Fore.BLUE
                + Style.BRIGHT
                + f"{player_Name}:\
 thanks for your help"
            )
            write("*you went out of the guild*")
            return False


# some another events you may encounter
Lisa_request_town = ""
bennet_job = "thief"


def asking2():
    global player_armor_stats
    global bennet_job
    global player_inventory
    global Lisa_request_town
    global strating_weapon
    global player_Health
    global bouns_Health
    global total_Health
    global player_Strengh
    global bouns_Strengh
    global total_Strengh
    global player_Agility
    global bouns_Agility
    global total_Agility
    global player_Intelligence
    global bouns_Agility
    global total_Agility
    global player_Dexterity
    global bouns_Dexterity
    global total_Dexterity
    global player_Wisdom
    global bouns_Wisdom
    global total_Wisdom
    global player_money
    global cost_money
    global player_points
    rare_events = ["The boy", "mystrey shop", "map man"]
    rare = random.randrange(100)
    random_rare_event = ""
    if rare < 30:
        random_rare_event = "map man"
    if rare in range(30, 60):
        random_rare_event = "mystrey shop"
    if rare > 60:
        random_rare_event = "The boy"
    write("1- explore the town ")
    write("2- start your joureny")
    the_leaving = input()
    while the_leaving not in ["1", "2"]:
        print("invalid input! try again!")
        print("1- explore the town ")
        print("2- start your joureny")
        the_leaving = input()
    if the_leaving == "1":
        write(
            "*you started walking in the town before you \
leave it to start your journey*"
        )
        if random_rare_event == "map man":
            write("*while you are walking you see\
 a man with so many papers*")
            write("*he sees you and wave to you to come*")
            write("map man: I see that you are a new adventruer")
            write(
                "map man: are you interested in buying some\
 maps for your joureny?"
            )
            write("1-take a look at the maps")
            write("2-leave")
            choice = input()
            while choice not in ["1", "2"]:
                print("invalid input! try again!")
                print("1-take a look at the maps")
                print("2-leave")
                choice = input()
            if choice == "1":
                player_points += 15
                write("map man: take a look on these ")
                write("*the maps seems that they are not very useful *")
                write("*there is a uniqe map that catched your attention*")
                write(
                    Fore.BLUE
                    + Style.BRIGHT
                    + f"{player_Name}:  \
can I buy this map?"
                )
                write("map man: yes, you can but its worthless ")
                write(
                    Fore.BLUE
                    + Style.BRIGHT
                    + f"{player_Name}:isn't it leading for treasure"
                )
                write(
                    "map man: this is what I thinked also \
but I couldn't know where it lead to "
                )
                write(
                    "*after hearing this, you decided \
to buy it to discover its secret*"
                )
                write(
                    Fore.BLUE
                    + Style.BRIGHT
                    + f"{player_Name}: 10 golds for the \
map. what do you say?"
                )
                player_money -= 10
                money()
                player_inventory.append("mysrtious map")
                write("*you bought the map and went on your way*")
            elif choice == "2":
                write("*you left the man and went on your way*")
        elif random_rare_event == "mystrey shop":
            write("*while exploring the town you see a strange shop*")
            write("*you enter the and its very dark inside*")
            write("*suddenly, a lady appeared from nowhere*")
            write("*you jumped in your place*")
            write(Fore.MAGENTA + "????: sorry if I scared you sweetie ")
            write(Fore.BLUE + Style.BRIGHT + f"{player_Name}:\
wh...who are you?")
            write(Fore.MAGENTA + "Lisa: I am Lisa , the owner of this shop")
            write(
                Fore.MAGENTA
                + "Lisa: hmm, let me guess, you want a \
something for your joureny,right? "
            )
            write("*you nodded*")
            write(
                Fore.MAGENTA
                + "Lisa: then wait me for a minute \
I will bring you something"
            )
            write(
                "*while waitng for 'Lisa' you \
started inspecting the shop *"
            )
            write(
                "*there is so many books here, looks like \
that 'Lisa' love reading*"
            )
            write(
                Fore.MAGENTA
                + "Lisa: I am back, I wish I \
didn't make you wait for so long"
            )
            write("*'Lisa' hands you a strange black egg*")
            player_inventory.append("Black Egg")
            write(
                Fore.BLUE
                + Style.BRIGHT
                + f"{player_Name}:but how is \
this supposed to be usefull?"
            )
            write(
                Fore.MAGENTA
                + "Lisa: you will know in right time\
, before I forget take this"
            )
            write("*'Lisa' gives you a envelope*")
            player_inventory.append("Lisa's envelope")
            write(
                Fore.MAGENTA
                + "Lisa: I want you to give \
it to someone Called 'Jean' "
            )
            Lisa_request_town = random.choice(visited_towns)
            write(
                Fore.MAGENTA
                + f"Lisa: you will find her at \
{Lisa_request_town}, give her the envelope and tell her its from me"
            )
            write("*you accepted Lisa's request, as a thanks for the egg *")
            write(
                Fore.MAGENTA
                + f"Lisa: before you \
leave take this as gift from me"
            )
            write(Fore.BLUE + Style.BRIGHT + "<glod +30>")
            player_money += 30
            money()
            write("*after that , you left the shop*")
            write(
                "*you turned around to look at the\
shop, but its not there!!*"
            )
            write("*the shop has completely disappeard!*")
            write(
                "*you were confused, however ,you\
went on your way*"
            )
        elif random_rare_event == "The boy":
            write(
                "*while walking on city before leaving\
you hear someone shouting*"
            )
            write("some man: SOMEONE CATCH  THIS LITTLE THIEF!")
            write(
                "*you saw a boy with white hair holding\
some and runnig with it*"
            )
            write("1-try to catch boy")
            write("2-do nothing")
            first_choice = input()
            while first_choice not in ["1", "2"]:
                print("invalid input! try again!")
                print("1-try to catch boy")
                print("2-do nothing")
                first_choice = input()
            if first_choice == "1":
                player_points += 25
                write(
                    "*you run after the boy, he was fast and\
 made you run after him for 1 hour*"
                )
                write("*after you catched him in a small street *")
                write("1-talk with him")
                write("2-give him to the guards of the town")
                choice = input()
                while choice not in ["1", "2"]:
                    print("invalid input! try again!")
                    print("1-talk with him")
                    print("2-give him to the guards of the town")
                    choice = input()
                if choice == "1":
                    player_points += 10
                    write(
                        Fore.BLUE
                        + Style.BRIGHT
                        + f"{player_Name}:hey kiddo,\
 what's your name?"
                    )
                    write("*the boy looks a little bit confused*")
                    write(Fore.RED + "Bennet: my name is 'Bennet'")
                    write(
                        Fore.BLUE
                        + Style.BRIGHT
                        + f"{player_Name}: can you tell \
me about yourself"
                    )
                    write(
                        "*after talking with 'Bennet', you \
knew that he is an orphan, and he is 14*"
                    )
                    write("*the reason he stole the food that he was hungry*")
                    write(
                        "*you told him to try to find a job, but he \
refused and said that he want to be an adventurer *"
                    )
                    write(
                        Fore.BLUE
                        + Style.BRIGHT
                        + f"{player_Name}:you can join the \
'special training' in the town"
                    )
                    write(Fore.RED + "Bennet: can this make\
 me an adventurer?")
                    write(
                        Fore.BLUE
                        + Style.BRIGHT
                        + f"{player_Name}:yes, \
but its a little hard so make sure you do your best, \
but promise me you will not return to stealing"
                    )
                    write(
                        Fore.RED
                        + "Bennet: I promise you I will not return \
to stealing and become an adventruer! "
                    )
                    bennet_job = "adventurer"
                    write("*you smiled and nodded*")
                    write(
                        "*after talking with 'Bennet', you \
return the food to man from the shop *"
                    )
                    write(
                        "the man: thank you adventurer, \
please take this as reward "
                    )
                    write(Fore.BLUE + Style.BRIGHT + "+30 gold")
                    player_money += 30
                    money()
                    player_points += 20
                    write("*after this, you went on your way*")
                if choice == "2":
                    player_points -= 10
                    write(
                        "*you gave the boy to the guards, then you\
 returned the food to man from the shop *"
                    )
                    write(
                        "the man: thank you adventurer\
, please take this as reward "
                    )
                    write(Fore.BLUE + Style.BRIGHT + "+30 gold")
                    player_money += 30
                    money()
                    player_points += 20
                    write("*after this, you went on your way*")
            elif first_choice == "2":
                write("*you went on your way as nothing happend*")
    else:
        return False


# your first town in the game and the begining of the game
weapon_stats = ""


def Before_leaving():
    global player_weapon
    global weapon_stats
    global player_inventory
    global player_Health
    global bouns_Health
    global total_Health
    global player_Strengh
    global bouns_Strengh
    global total_Strengh
    global player_Agility
    global bouns_Agility
    global total_Agility
    global player_Intelligence
    global bouns_Agility
    global total_Agility
    global player_Dexterity
    global bouns_Dexterity
    global total_Dexterity
    global player_Wisdom
    global bouns_Wisdom
    global total_Wisdom
    global player_money
    global cost_money
    global player_points
    write(
        "*Now after you become 24 this year, you have made \
up your mind that you will start your own joureny*"
    )
    write(
        f"*you went to {Starting_Town}'s adventurer guild to \
make your first steps in this world*"
    )
    write(
        "*you entered the place and it has \
lot of people in it,you go to the \
registration centre and found an Elf women with short brown hair*"
    )
    write(
        Fore.CYAN
        + "Janna: Hello my name is 'Janna', I am the the\
 secretary here , how can I help you? "
    )
    write(
        Fore.BLUE
        + Style.BRIGHT
        + f"{player_Name}: I want \
to registair as an adventurer "
    )
    write(
        Fore.CYAN
        + "Janna: then first please complete \
this form with your information"
    )
    write("*you completed the form and give it to 'Janna'*")
    write(Fore.CYAN + "Janna: second choose your class as an adventurer")
    print(
        Fore.RED
        + "Warning: you can't change your\
 class to the end of the game!"
    )
    choosing_class()
    write(Fore.CYAN + f"Janna: {class_Phrase}")
    write(Fore.CYAN + "Janna: take these plese")
    player_inventory.append("adventurers badge")
    player_points += 10
    player_money += 100
    write(Fore.BLUE + Style.BRIGHT + "+adventurers badge , +100 gold")
    money()
    write(Fore.CYAN + "Janna: here is your weapon")
    write(Fore.BLUE + Style.BRIGHT + f"+{player_weapon}")
    bouns_Strengh += 3
    weapon_stats = "str +3"
    player_inventory.append(player_weapon)
    write(Fore.CYAN + "Janna: now you are offically an adventure")
    write(Fore.CYAN + "Janna:feel free to ask me about anything")
    asking1()
    write(
        "*now you can start your joureny, would you \
start or just explore the town a little bit?*"
    )
    asking2()
    write(
        f"*after walking for some time in {Starting_Town} \
you left the town to start your joureny*"
    )


# random events
# the old hut
def event1():
    global player_Hearts
    global player_points
    global player_money
    global fight_condition
    global total_Health
    global player_Health
    global bouns_Health
    global monster_damege
    global monster_health
    monster = random.choice(Normal_Monsters)
    write(
        "*while walking, you found old hut, \
there seems to something inside it*"
    )
    write("1-enter the hut.  2-leave")
    choice = input()
    while choice not in ["1", "2"]:
        print("invalid input! try again!")
        print("1-enter the hut.  2-leave")
        choice = input()
    if choice == "1":
        player_points += 15
        write(
            "*you entered the hut, you found a\
skeleton corpse for someone*"
        )
        write(Fore.BLUE + Style.BRIGHT + "gold +15  +note ")
        player_money += 15
        money()
        write(
            "*you found some gold and a note, you\
found nothing else and leave*"
        )
        write(f"*suddenliy, two {monster} appered in front of you!*")
        total_Health = player_Health + bouns_Health
        total_Strengh = player_Strengh + bouns_Strengh
        monster_health = random.randrange(20, 30)
        monster_damege = random.randrange(5, 10)
        write(
            f"1-fight  (your stats) hp:{total_Health} \
strengh:{total_Strengh}"
        )
        print(
            f"(enemy stats) hp:{monster_health}\
strengh:{monster_damege}"
        )
        print("2-run")
        choice2 = input()
        while choice2 not in ["1", "2"]:
            print("invalid input! try again!")
            print("1-fight   2-run")
            choice2 = input()
        if choice2 == "1":
            fight()
            if fight_condition == "win":
                write(Fore.BLUE + Style.BRIGHT + "gold +20")
                player_money += 20
                money()
                player_points += 12
                write(
                    f"*after you defeted the two \
{monster} you read the note*"
                )
                write(
                    "*its a will from an former adventure\
, looks like it was his final words *"
                )
                write("1-bury the corpse   2- leave")
                choice3 = input()
                while choice not in ["1", "2"]:
                    print("invalid input! try again!")
                    print("1-bury the corpse   2- leave")
                    choice3 = input()
                if choice3 == "1":
                    write("*you buried his corpse as a way for respect*")
                    player_points += 7
                    write("*after you finshed, you went on your way *")
                elif choice3 == "2":
                    player_points += 2
                    write("*you left the corpse,then you went on your way*")
            elif fight_condition == "lose":
                player_Hearts -= 1
                print(Fore.RED + "<you lost a Heart!>")
                print(f"your Hearts:{player_Hearts}")
                write(
                    "*you took a lot of damege ,you didnt\
have any chance to win this fight*"
                )
                player_money -= 15
                money()
                player_points -= 3
                write(Fore.RED + Style.BRIGHT + "gold -15  -note")
                write(
                    "*you left the place,but the gold \
and the note fall from your pockets*"
                )
                write("*after this you went on your way*")
        elif choice2 == "2":
            player_points += 1
            write("*you ran fast away from the place*")
            write("*after you ran away, you went on your way*")
    elif choice == "2":
        player_points += 7
        write("*you decided that it might be a trap*")
        write("*you left the hut, and went on your way*")


# helping the lady frm the river
def event2():
    global total_Strengh
    global player_Hearts
    global player_money
    global player_points
    write("*while waking near the river, you hear someone shouting*")
    write("?????:SOMEONE, PLEASE HELP ME!!")
    write("*there is a lady drowning in the river!*")
    total_Strengh = player_Strengh + bouns_Strengh
    rate = 50 + total_Strengh
    succes = random.randrange(100)
    write(
        f"1-try helping her <{rate}%>   \
2- leave her   3- call someone for help"
    )
    choice = input()
    while choice not in ["1", "2", "3"]:
        print("invalid input! try again!")
        print(f"1-try helping her <{rate}%>   2- leave her")
        choice = input()
    if choice == "1":
        if succes <= rate:
            print(Fore.GREEN + "<succed!>")
            player_points += 12
            write("*you managed in helping the lady from drowning*")
            write(
                "*the lady was hardly breathing, but after \
catching her breath*"
            )
            write(
                "*she thanks you for helping and gives \
you a bag of gold as reward *"
            )
            print(Fore.BLUE + Style.BRIGHT + "<gold +50>")
            player_money += 50
            money()
            write("*after the lady has left, you went on your way*")
        else:
            print(Fore.RED + "<failed!>")
            player_points += 2
            player_Hearts -= 1
            print(Fore.RED + "<you lost a heart!>")
            write(f"your hearts: {player_Hearts}")
            write("*althogh you tried hard to help her*")
            write(
                "the river stream was strong,\
 so stream taked you also away"
            )
            write(
                "*before you and the lady drown, some \
villagers from near helps you*"
            )
            write(
                "*after you rested , you thanked \
the villagers for the help*"
            )
            write("*after that you went on your way*")
    elif choice == "2":
        player_points -= 7
        write("*you think its some kind of hallucination*")
        write("*after that, you went on your way*")
    elif choice == "3":
        player_points += 5
        write("*you runed fast to found someone that can help *")
        write("*you founded some villagers, you told them about the lady*")
        write("*after some time, you and villagers rescued the lady*")
        write("*she thanks you for all your effort and leave*")
        write("after that, you went on your way")


# thieves
def event3():
    global player_weapon
    global player_class
    global bouns_Strengh
    global bouns_Intelligence
    global bouns_Dexterity
    global weapon_stats
    global fight_condition
    global total_Health
    global player_Health
    global bouns_Health
    global monster_damege
    global monster_health
    global player_Hearts
    global total_Agility
    global player_points
    global player_money
    global total_Strengh
    write("*you continue your joureny, you find some kind of wooden bridge*")
    write("*the small bridge leeds to other side as there is huge groove*")
    write("1-cross the bridge  2-continue walking on your way ")
    choice = input()
    while choice not in ["1", "2"]:
        print("invalid input! try again!")
        print("1-cross the bridge  2-continue walking on your way ")
        choice = input()
    if choice == "1":
        write(
            "*you cross the bridge , while you are in the\
 middle of it, some bandits appear*"
        )
        write(
            "the bandits: give us your money or\
 we will cut the bridge's rope!"
        )
        write(
            "*you looked underneath you , you realized \
that if you fall from this far you will die*"
        )
        total_Agility = player_Agility + bouns_Agility
        rate = 50 + total_Agility
        succes = random.randrange(100)
        write(f"1- run to the other side <{rate}%>   2- give them money")
        choice2 = input()
        while choice2 not in ["1", "2"]:
            print("invalid input! try again!")
            print(f"1- run to the other side <{rate}%>   2- give them money")
            choice2 = input()
        if choice2 == "1":
            if succes <= rate:
                player_points += 10
                print(Fore.GREEN + "<Succed!>")
                write("*you ran as fast as you to other side *")
                write("*before they cut the rope and the bridge collapse*")
                write(
                    "*you reached the other side!\
the bandits looked at you angrily*"
                )
                if player_class == "Mage" or player_class == "Archer":
                    write(
                        "*as a revange you hit them \
from a far as you can fight from a far*"
                    )
                    write("*they retreaded after they sufferd some injuries*")
                    player_points += 5
                    write("*after what happend, you went on your way *")
                else:
                    write(
                        "*as you cant fight them \
from this far , you went on your way*"
                    )
            else:
                player_points -= 5
                print(Fore.RED + "<Failed!>")
                write("*you ran as fast as you to other side*")
                write("*they cut the rope and the bridge collapse*")
                write(
                    "*Unfortunately, you didnt reach the\
 other side and fall from the bridge!*"
                )
                write(
                    "*you tried hard to hold on \
anything to survive from the fall*"
                )
                write(
                    "*you couldint but you managed to\
 fall on some tree so you dont take too much damege*"
                )
                player_Hearts -= 1
                print(Fore.RED + "you lost a Heart!")
                print(f"your Hearts:{player_Hearts}")
                write(
                    "*after you rested for some \
time, you went on your way*"
                )
        elif choice2 == "2":
            player_points += 3
            if player_money >= 20:
                player_money -= 20
                print(Fore.RED + "gold -20")
                money()
                write("*you gave them some money, and they left*")
                write("*after what happend, you went on your way*")
            else:
                print(Fore.RED + f"gold -{player_money}")
                player_money = 0
                money()
                write("*you gave them all your money, and they left*")
                write("*after what happend, you went on your way*")
    elif choice == "2":
        write(
            "*you ignored the bridge and \
continued walking, but some bandits appear*"
        )
        write(
            "the bandits: give us your \
money if you want to survive!"
        )
        write(
            "*you look around you, there are \
five of them , you cant escape easliy*"
        )
        total_Health = player_Health + bouns_Health
        total_Strengh = player_Strengh + bouns_Strengh
        monster_health = random.randrange(30, 45)
        monster_damege = random.randrange(10, 20)
        write(
            f"1-fight  (your stats) hp:{total_Health} \
strengh:{total_Strengh}"
        )
        print(
            f"(enemy stats) hp:{monster_health} \
strengh:{monster_damege}"
        )
        print("2-give them money")
        choice2 = input()
        while choice2 not in ["1", "2"]:
            print("invalid input! try again!")
            print(
                f"1-fight  (your stats) hp:{total_Health}\
strengh:{total_Strengh}"
            )
            print(
                f"(enemy stats) hp:{monster_health}\
strengh:{monster_damege}"
            )
            print("2-give them money")
            choice2 = input()
        if choice2 == "1":
            fight()
            if fight_condition == "win":
                write(Fore.BLUE + Style.BRIGHT + "gold +25")
                player_money += 25
                money()
                player_points += 17
                loot = ["Blasting wand", "long sword", "sheen dagger"]
                random_loot = random.choice(loot)
                if random_loot == "Blasting wand":
                    player_weapon = "Blasting wand"
                    ran_weapon_stats = "int +5   str +3"
                    weapon_int = 5
                    weapon_str = 3
                    weapon_dex = 0
                elif random_loot == "long sword":
                    player_weapon = "long sword"
                    ran_weapon_stats = "str +7"
                    weapon_str = 7
                    weapon_dex = 0
                    weapon_int = 0
                elif random_loot == "sheen dagger":
                    player_weapon = "sheen dagger"
                    ran_weapon_stats = "dex +3   str +4"
                    weapon_dex = 3
                    weapon_str = 4
                    weapon_int = 0
                write("*they retreat after you win the fight*")
                write(
                    f"*they drop some gold and \
a weapon its {random_loot}*"
                )
                write(f"1- take the weapon (stats: {ran_weapon_stats})")
                print(f"(your weapon stats: {weapon_stats})")
                print("2- leave it")
                choice3 = input()
                while choice3 not in ["1", "2"]:
                    print("invalid input! try again!")
                    print(f"1- take the weapon (stats: {ran_weapon_stats})")
                    print(f"(your weapon stats: {weapon_stats})")
                    print("2- leave it")
                    choice3 = input()
                if choice3 == "1":
                    weapon_stats = ran_weapon_stats
                    bouns_Strengh = weapon_str
                    bouns_Intelligence = weapon_int
                    bouns_Dexterity = weapon_dex
                    write(Fore.BLUE + Style.BRIGHT + f"{weapon_stats}")
                    write("*you took the weapon and went on your way*")
                else:
                    write("*you left the weapon and went on your way*")
            else:
                player_Hearts -= 1
                print(Fore.RED + "you lost a Heart!")
                print(f"your Hearts:{player_Hearts}")
                player_money -= 12
                money()
                player_points -= 5
                print(Fore.RED + "gold -12")
                write(
                    "*because of thier quantity \
you lost the fight *"
                )
                write(
                    "*you managed to escape from them \
but you lose some gold*"
                )
                write(
                    "*after you rested for some time,\
you went on your way*"
                )
        elif choice2 == "2":
            player_points += 5
            if player_money >= 20:
                player_money -= 20
                money()
                print(Fore.RED + "gold -20")
                write("*you gave them some money, and they left*")
                write("*after what happend, you went on your way*")
            else:
                print(Fore.RED + f"gold -{player_money}")
                player_money = 0
                money()
                write("*you gave them all your money, and they left*")
                write("*after what happend, you went on your way*")


# the cave
def event4():
    global player_Hearts
    global player_money
    global player_Strengh
    global player_Agility
    global player_Intelligence
    global player_Dexterity
    global player_Wisdom
    global player_Health
    global fight_condition
    global monster_damege
    global monster_health
    global total_Strengh
    global total_Health
    global player_points
    enemy = random.choice(Normal_Monster)
    events = ["enemy", "small lake"]
    random_event = random.choice(events)
    write("*you found a small cave while exploring the area*")
    write("*the cave looks quite , you decided you will take a little nap*")
    write("*on closing your eyes , you hear some sound from the cave inside*")
    write("1- sleep   2- go check the sound")
    choice = input()
    while choice not in ["1", "2"]:
        print("invalid input! try again!")
        print("1-sleep   2- go check the sound")
        choice = input()
    if choice == "1":
        if random_event == "enemy":
            player_points -= 5
            write("*while sleeping you wake to a hit in your head*")
            write(f"*you stand up quickly and see a {enemy} in front of you*")
            total_Health = player_Health + bouns_Health
            total_Strengh = player_Strengh + bouns_Strengh
            monster_health = random.randrange(20, 30)
            monster_damege = random.randrange(10, 15)
            write(
                f"1-fight  (your stats) hp:{total_Health} \
strengh:{total_Strengh}"
            )
            print(
                f"(enemy stats) hp:{monster_health}\
strengh:{monster_damege}"
            )
            print("2-retreat")
            choice2 = input()
            while choice not in ["1", "2"]:
                print("invalid input! try again!")
                print("1-fight   2- retreat")
                choice2 = input()
            if choice2 == "1":
                fight()
                if fight_condition == "win":
                    write(Fore.BLUE + Style.BRIGHT + "gold +10")
                    player_money += 10
                    money()
                    player_points += 10
                    write("*after you won the fight , you went on your way*")
                elif fight_condition == "lose":
                    print(Fore.RED + "gold -7")
                    player_money -= 7
                    money()
                    player_points -= 5
                    write(
                        "*you didnt suffer a lot from \
this fight but you lost some gold*"
                    )
                    write("*you left the cave and went on your way *")
            elif choice2 == "2":
                write("*you left the cave as it looks like its home*")
                write("*after that, you went on your way*")
        else:
            player_Hearts += 1
            player_points += 10
            print(Fore.GREEN + "you gained a heart!")
            print(f"your hearts :{player_Hearts}")
            write(
                "*after you slept you feel very well and\
ready to continue your journey*"
            )
            write("*you left the cave and went on your way*")
    else:
        if random_event == "enemy":
            player_points += 10
            write(f"*you invistagte about the sound , its a {enemy}!*")
            write("*looks like he didnt notice you*")
            total_Strengh = player_Strengh + bouns_Strengh
            rate = 45 + total_Strengh
            succes = random.randrange(100)
            total_Health = player_Health + bouns_Health
            total_Strengh = player_Strengh + bouns_Strengh
            monster_health = random.randrange(20, 30)
            monster_damege = random.randrange(10, 15)
            write(f"1- ambush <{rate}%> ")
            print(
                f"2-fight  (your stats) hp:{total_Health}\
strengh:{total_Strengh}"
            )
            print(
                f"({enemy} stats) hp:{monster_health} \
strengh:{monster_damege}"
            )
            choice2 = input()
            while choice2 not in ["1", "2"]:
                print("invalid input! try again!")
                print(f"1- ambush <{rate}%>")
                print(
                    f"2-fight  (your stats) hp:{total_Health}\
strengh:{total_Strengh}"
                )
                print(
                    f"(enemy stats) hp:{monster_health}\
strengh:{monster_damege}"
                )
                choice2 = input()
            if choice2 == "1":
                if succes <= rate:
                    print(Fore.GREEN + "<Succed!>")
                    player_points += 15
                    write("*you managed to finish him with single strike*")
                    write(
                        "*before you leave the cave\
you see something shiny*"
                    )
                    print(Fore.BLUE + Style.BRIGHT + "gold +30")
                    write("*its a bag of gold! , it has 30 gold*")
                    write(
                        "*after that , you left the \
cave and went on your way*"
                    )
                else:
                    print(Fore.RED + "<Failed!>")
                    write(f"*the {enemy} blocks your attack*")
                    write("*you prepare to enter the fight*")
                    total_Health = player_Health + bouns_Health
                    total_Strengh = player_Strengh + bouns_Strengh
                    monster_health = random.randrange(20, 30)
                    monster_damege = random.randrange(10, 15)
                    fight()
                    if fight_condition == "win":
                        write(Fore.BLUE + Style.BRIGHT + "gold +30")
                        player_money += 30
                        money()
                        player_points += 15
                        write(
                            "*before you leave the cave\
you see something shiny*"
                        )
                        write("*its a bag of gold! , it has 30 gold*")
                        write(
                            "*after that , you left\
the cave and went on your way*"
                        )
                    else:
                        print(Fore.RED + "gold -5")
                        player_money -= 5
                        money()
                        player_points -= 5
                        write(
                            "*you didnt suffer a lot \
from this fight but you lost some gold*"
                        )
                        write("*you left the cave and went on your way *")
            elif choice2 == "2":
                fight()
                if fight_condition == "win":
                    write(Fore.BLUE + Style.BRIGHT + "gold +30")
                    player_money += 30
                    money()
                    player_points += 15
                    write(
                        "*before you leave the cave\
 you see something shiny*"
                    )
                    write("*its a bag of gold! , it has 30 gold*")
                    write(
                        "*after that , you left the \
cave and went on your way*"
                    )
                elif fight_condition == "lose":
                    print(Fore.RED + "gold -5")
                    player_money -= 5
                    money()
                    player_points -= 5
                    write(
                        "*you didnt suffer a lot from \
this fight but you lost some gold*"
                    )
                    write("*you left the cave and went on your way *")
        elif random_event == "small lake":
            player_points += 20
            write("*yougo deeper into the cave but its its dark inside*")
            write(
                "*after a few steps you found\
 a small blue luminous lake*"
            )
            write(
                "*you rememberd hearing stories about \
some magical lakes that can strenghen your body*"
            )
            write(
                "*you made sure first that the water \
is safe, its seems that the lake is safe*"
            )
            write(
                "*you put yourself in the water slowley \
,and started relaxing*"
            )
            write("...")
            write(Fore.MAGENTA + Style.BRIGHT + "<your\
 all stats increased +2 !>")
            player_Health += 20
            player_Strengh += 2
            player_Agility += 2
            player_Intelligence += 2
            player_Dexterity += 2
            player_Wisdom += 2
            write(
                "*after you rested in the lake for a \
while, you feel you are a new person*"
            )
            write(
                "*after resting in the lake , you\
 left the cave and went on your way*"
            )


# the dwarf
poison_resist = "off"


def event5():
    global total_Health
    global total_Strengh
    global total_Agility
    global total_Dexterity
    global total_Intelligence
    global total_Wisdom
    global player_Hearts
    global poison_resist
    global player_points
    global player_money
    global player_Strengh
    global player_Agility
    global player_Intelligence
    global player_Dexterity
    global player_Wisdom
    global player_Health
    write(
        "*while walking in the woods, you\
 found a dwarf collecting some plants*"
    )
    write("*but there is a wolf ready to a attack the dwarf!*")
    write("1-help him  2-watch him")
    choice = input()
    while choice not in ["1", "2"]:
        print("invalid input! try again!")
        print("1-help him  2-watch him")
        choice = input()
    if choice == "1":
        player_points += 17
        write(
            "*you attack the wolf first \
and kil it with single hit*"
        )
        write("*the dwarf looks surprised , he comes to you*")
        write(Fore.GREEN + "olaf: I am olaf, \
thanks for saving me, advevnturer")
        write(
            Fore.BLUE
            + Style.BRIGHT
            + f"{player_Name}: no \
need for thanks, its my job"
        )
        write(
            Fore.GREEN
            + "olaf: can you wait for \
some time? I will bring something"
        )
        write("*he goes to his bag and bring some herbs *")
        write(
            "*he mix them and put them with\
 water, looks like he is making some potion*"
        )
        write(Fore.GREEN + "olaf: take this please as gift for saving me")
        potions_colors = [
            "red",
            "blue",
            "green",
            "yellow",
            "purple",
            "gray",
            "black",
            "white",
            "orange",
        ]
        potion_color = random.choice(potions_colors)
        effects = ["str", "int", "dex", "wis", \
                   "agi", "hp", "poison resist", "points"]
        random_effect = random.choice(effects)
        if random_effect == "str":
            write(f"*he gives you a {potion_color} potion*")
            write(
                Fore.BLUE
                + Style.BRIGHT
                + f"{player_Name}:is\
it safe to drink it?"
            )
            write(
                Fore.GREEN
                + "olaf: not only safe but its \
very useful, drink it and see by yourself"
            )
            write(
                "*you started drinking the potion \
to the end , it tastes bad*"
            )
            player_Strengh += 5
            write(Fore.BLUE + Style.BRIGHT + "<your\
 Strengh has increased +5 !> ")
            print(f"your Strengh: {total_Strengh}")
            write(
                Fore.GREEN
                + "olaf:its taste might \
be bad at least it will benfits you"
            )
            write(
                "*you thanked olaf for the gift, \
after that you went on your way*"
            )
        elif random_effect == "int":
            write(f"*he gives you a {potion_color} potion*")
            write(
                Fore.BLUE
                + Style.BRIGHT
                + f"{player_Name}:\
is it safe to drink it?"
            )
            write(
                Fore.GREEN
                + "olaf: not only safe but its\
 very useful, drink it and see by yourself"
            )
            write(
                "*you started drinking the potion\
to the end , it tastes bad*"
            )
            player_Intelligence += 5
            write(
                Fore.BLUE
                + Style.BRIGHT
                + "<your \
Intelligence has increased +5 !> "
            )
            print(f"your Intelligence: {total_Intelligence}")
            write(
                Fore.GREEN
                + "olaf:its taste might \
be bad at least it will benfits you"
            )
            write(
                "*you thanked olaf for the gift, \
after that you went on your way*"
            )
        elif random_effect == "dex":
            write(f"*he gives you a {potion_color} potion*")
            write(
                Fore.BLUE
                + Style.BRIGHT
                + f"{player_Name}:is \
it safe to drink it?"
            )
            write(
                Fore.GREEN
                + "olaf: not only safe but its \
very useful, drink it and see by yourself"
            )
            write(
                "*you started drinking the potion to \
the end , it tastes bad*"
            )
            player_Dexterity += 5
            write(Fore.BLUE + Style.BRIGHT + "<your Dexterity\
 has increased +5 !> ")
            print(f"your Dexterity: {total_Dexterity}")
            write(
                Fore.GREEN
                + "olaf:its taste might be bad at \
least it will benfits you"
            )
            write(
                "*you thanked olaf for the gift, after \
that you went on your way*"
            )
        elif random_effect == "wis":
            write(f"*he gives you a {potion_color} potion*")
            write(
                Fore.BLUE
                + Style.BRIGHT
                + f"{player_Name}:is\
it safe to drink it?"
            )
            write(
                Fore.GREEN
                + "olaf: not only safe but its \
very useful, drink it and see by yourself"
            )
            write(
                "*you started drinking the potion \
to the end , it tastes bad*"
            )
            player_Wisdom += 5
            write(Fore.BLUE + Style.BRIGHT + "<your\
 Wisdom has increased +5 !> ")
            print(f"your Wisdom: {total_Wisdom}")
            write(
                Fore.GREEN
                + "olaf:its taste might be bad at\
least it will benfits you"
            )
            write(
                "*you thanked olaf for the gift, after that\
you went on your way*"
            )
        elif random_effect == "agi":
            write(f"*he gives you a {potion_color} potion*")
            write(
                Fore.BLUE
                + Style.BRIGHT
                + f"{player_Name}:is\
it safe to drink it?"
            )
            write(
                Fore.GREEN
                + "olaf: not only safe but its\
 very useful, drink it and see by yourself"
            )
            write(
                "*you started drinking the potion to\
the end , it tastes bad*"
            )
            player_Agility += 5
            write(Fore.BLUE + Style.BRIGHT + "<your \
Agility has increased +5 !> ")
            print(f"your Agility: {total_Agility}")
            write(
                Fore.GREEN
                + "olaf:its taste might \
be bad at least it will benfits you"
            )
            write(
                "*you thanked olaf for the gift, \
after that you went on your way*"
            )
        elif random_effect == "hp":
            write(f"*he gives you a {potion_color} potion*")
            write(
                Fore.BLUE
                + Style.BRIGHT
                + f"{player_Name}:is \
it safe to drink it?"
            )
            write(
                Fore.GREEN
                + "olaf: not only safe but its\
 very useful, drink it and see by yourself"
            )
            write(
                "*you started drinking the potion to\
the end , it tastes a a little bit good !*"
            )
            write(
                "*suddenly, you feel a pian in your \
chest, but after a few seconds its gone*"
            )
            player_Health += 15
            write(Fore.BLUE + Style.BRIGHT + "<your \
Health has increased +15 !> ")
            print(f"your Health: {total_Health}")
            write(
                Fore.GREEN
                + "olaf:its taste might be \
bad at least it will benfits you"
            )
            write(
                "*you thanked olaf for the gift, \
after that you went on your way*"
            )
        elif random_effect == "poison resist":
            player_points += random.randrange(15, 30)
            write(f"*he gives you a {potion_color} potion*")
            write(Fore.BLUE + Style.BRIGHT + f"{player_Name}\
:is it safe to drink it?")
            write(
                Fore.GREEN
                + "olaf: not only safe but its\
very useful, drink it and see by yourself"
            )
            write(
                "*you started drinking the potion to the end , its\
 taste is not very bad*"
            )
            write(
                "*you started feeling pain in all your \
body, but after a few seconds its gone*"
            )
            poison_resist = "on"
            write(
                Fore.BLUE
                + Style.BRIGHT
                + "<you gained\
poison resist+> "
            )
            print("*your now immune to poisin!*")
            write(
                Fore.GREEN
                + "olaf:its taste might be \
bad at least it will benfits you"
            )
            write(
                "*you thanked olaf for the gift, after\
that you went on your way*"
            )
        elif random_effect == "points":
            write(f"*he gives you a {potion_color} drink*")
            write(
                Fore.GREEN
                + "olaf: this is special drink my \
family teached it to me"
            )
            write(Fore.GREEN + "olaf: it will make you feel a lot better")
            write(
                "*you started drinking the drink to the end \
, it tastes amazing!*"
            )
            player_points += 30
            player_Hearts += 1
            print(Fore.GREEN + Style.BRIGHT + "<you gained a heart!>")
            print(f"your Hearts: {player_Hearts}")
            write("*you feel much better after drinking it,*")
            write(
                "*you thanked olaf for the gift,\
 after that you went on your way*"
            )
    elif choice == "2":
        player_points -= 8
        write("*you are hiding and waiting for what will happen*")
        write("*the wolf jumped on the dwarf and trying to eat him*")
        write(
            "*the dwarf hit the wolf with small hammer\
, looks like the wolf is now angry*"
        )
        write(
            "*they fought roughlty, but after a while\
 the dwarf maneged to kill the wolf*"
        )
        write("*he sufferd a lot , so he left the woods*")
        write("*after that you went on your way")


# the farmer and his corps and the bear
def event6():
    global player_money
    global player_Intelligence
    global player_Wisdom
    global player_Strengh
    global player_Name
    global total_Wisdom
    global total_Intelligence
    global player_Hearts
    global fight_condition
    global total_Strengh
    global monster_health
    global monster_damege
    global total_Health
    global total_Agility
    global player_points
    write("*while walking on the fields, you see a farmer waving to you*")
    write("farmer: sorry adventurer but there is some animal eating my corps")
    write("farmer: can you hunt it and I will reward you")
    write("1-help the farmer  2-go on your way")
    choice = input()
    while choice not in ["1", "2"]:
        print("invalid input! try again!")
        print("1-help the farmer  2-go on your way")
        choice = input()
    if choice == "1":
        player_points += 10
        write(
            "*you told the farmer that you will \
do your best to catch that animal*"
        )
        write("*farmer: I very thankful, and I hope you catch it*")
        write("*you waited till the night till the animal appeared*")
        write("*the animal that was eating the corps was a bear!*")
        write("*you still hiding and it seems it didn't notice you*")
        total_Wisdom = player_Wisdom + bouns_Wisdom
        total_Health = player_Health + bouns_Health
        total_Strengh = player_Strengh + bouns_Strengh
        total_Intelligence = player_Intelligence + bouns_Intelligence
        monster_health = random.randrange(30, 40)
        monster_damege = random.randrange(8, 12)
        rate1 = 45 + total_Strengh
        rate2 = 48 + total_Intelligence
        rate3 = 45 + total_Wisdom
        succes = random.randrange(100)
        print(f"(your stats) hp:{total_Health}  strengh:{total_Strengh}")
        print(
            f"(Bear stats) hp:{monster_health}\
strengh:{monster_damege}"
        )
        print(
            f"1-ambush <{rate1}%>  2-set a trap\
<{rate2}%>  3-tame it <{rate3}%>  4-fight"
        )
        choice2 = input()
        while choice2 not in ["1", "2", "3", "4"]:
            print("invalid input! try again!")
            print(f"(your stats) hp:{total_Health}  strengh:{total_Strengh}")
            print(
                f"(Bear stats) hp:{monster_health} \
strengh:{monster_damege}"
            )
            print(
                f"1-ambush <{rate1}%>  2-set a trap\
<{rate2}%>  3-tame it <{rate3}%>  4-fight"
            )
            choice2 = input()
        write("...")
        if choice2 == "1":
            if succes <= rate1:
                print(Fore.GREEN + "<Succed!>")
                player_points += 15
                write("*you took your chance and jumped on the bear!*")
                write("*you deliver him a strong hit that he fall down*")
                monster_health = random.randrange(15, 20)
                monster_damege = random.randrange(6, 10)
                write("*you started to fight the bear while he still weak *")
                fight()
                if fight_condition == "win":
                    player_points += 15
                    player_Strengh += 2
                    write("*you managed to kill the bear!*")
                    write("*you returned to the \
farmer while holding the bear's head*")
                    write(
                        Fore.BLUE
                        + Style.BRIGHT
                        + f"{player_Name}:\
your crops can rest now  \
*you show him the bear's head* "
                    )
                    write("Farmer: I am very thankful \
to your help ,adventurer")
                    write(
                        "Farmer: here is your, its not\
very much tho  *he hands you a bag of gold*"
                    )
                    player_money += 30
                    print(Fore.BLUE + Style.BRIGHT + f"<gold +30>")
                    money()
                    write(
                        "*you thanked the Farmer for the\
reward , after this you went on your way*"
                    )
                elif fight_condition == "lose":
                    player_points -= 5
                    player_Hearts -= 1
                    print(
                        Fore.RED
                        + f"<you lost a heart!> \
your hearts:{player_Hearts}"
                    )
                    write(
                        "*before you deliver the last hit to the bear, \
the bear knock you down and the bear manage to escape*"
                    )
                    write(
                        "*you returned to the Farmer and\
informed him with what what happend*"
                    )
                    write(
                        "farmer: *sigh* thanks adventurer, but I think\
 I will need some proffesinals to help"
                    )
                    write("*after that you went on your way*")
            elif succes > rate1:
                print(Fore.RED + "<Failed!>")
                write("*you took your chance and jumped on the bear!*")
                write(
                    "*Unfortunately, the bear notice \
and hit you back, you get ready fight!*"
                )
                monster_health = random.randrange(35, 45)
                monster_damege = random.randrange(10, 15)
                fight()
                if fight_condition == "win":
                    player_points += 15
                    player_Strengh += 2
                    write("*you managed to kill the bear!*")
                    write(
                        "*you returned to the \
farmer while holding the bear's head*"
                    )
                    write(
                        Fore.BLUE
                        + Style.BRIGHT
                        + f"{player_Name}:\
your crops can rest now \
 *you show him the bear's head* "
                    )
                    write(
                        "Farmer: I am very thankful \
to your help ,adventurer"
                    )
                    write(
                        "Farmer: here is your, its not \
very much tho  *he hands you a bag of gold*"
                    )
                    player_money += 30
                    print(Fore.BLUE + Style.BRIGHT + f"<gold +30>")
                    money()
                    write(
                        "*you thanked the Farmer for the reward \
, after this you went on your way*"
                    )
                elif fight_condition == "lose":
                    player_points -= 5
                    player_Hearts -= 1
                    print(
                        Fore.RED
                        + f"<you lost a heart!>\
your hearts:{player_Hearts}"
                    )
                    write(
                        "*before you deliver the last hit to the bear, \
the bear knock you down and the bear manage to escape*"
                    )
                    write(
                        "*you returned to the Farmer\
and informed him with what what happend*"
                    )
                    write(
                        "farmer: *sigh* thanks adventurer, but I think I \
will need some proffesinals to help"
                    )
                    write("*after that you went on your way*")
        elif choice2 == "2":
            if succes <= rate2:
                print(Fore.GREEN + "<Succed!>")
                player_points += 15
                write("*you set a trap for the bear*")
                write("*he falls to the trap and get knocked*")
                monster_health = random.randrange(12, 17)
                monster_damege = random.randrange(5, 8)
                write(
                    "*you started a fight the bear \
while he still weak *"
                )
                fight()
                if fight_condition == "win":
                    player_points += 15
                    player_Intelligence += 2
                    write("*you managed to kill the bear!*")
                    write(
                        "*you returned to the farmer\
while holding the bear's head*"
                    )
                    write(
                        Fore.BLUE
                        + Style.BRIGHT
                        + f"{player_Name}:\
your crops can rest now  \
*you show him the bear's head* "
                    )
                    write("Farmer: I am very thankful \
to your help ,adventurer")
                    write(
                        "Farmer: here is your, its not very\
much tho  *he hands you a bag of gold*"
                    )
                    player_money += 30
                    print(Fore.BLUE + Style.BRIGHT + f"<gold +30> ")
                    money()
                    write(
                        "*you thanked the Farmer for the reward \
, after this you went on your way*"
                    )
                elif fight_condition == "lose":
                    player_points -= 5
                    player_Hearts -= 1
                    print(
                        Fore.RED
                        + f"<you lost a heart!>  \
your hearts:{player_Hearts}"
                    )
                    write(
                        "*before you deliver the last hit to the bear, \
the bear knock you down and the bear manage to escape*"
                    )
                    write(
                        "*you returned to the Farmer and \
informed him with what what happend*"
                    )
                    write(
                        "farmer: *sigh* thanks adventurer\
, but  think I will\
 need some proffesinals to help"
                    )
                    write("*after that you went on your way*")
            elif succes > rate2:
                print(Fore.RED + "<Failed!>")
                write("*you set a trap for the bear*")
                write("*he doesnt fall to the trap and notice you*")
                monster_health = random.randrange(35, 45)
                monster_damege = random.randrange(10, 15)
                write("*you started a fighting the bear as he notice you*")
                fight()
                if fight_condition == "win":
                    player_points += 15
                    player_Intelligence += 2
                    write("*you managed to kill the bear!*")
                    write(
                        "*you returned to the farmer\
while holding the bear's head*"
                    )
                    write(
                        Fore.BLUE
                        + Style.BRIGHT
                        + f"\
{player_Name}: your crops can rest now \
 *you show him the bear's head* "
                    )
                    write(
                        "Farmer: I am very thankful\
to your help ,adventurer"
                    )
                    write(
                        "Farmer: here is your, its not very much tho \
 *he hands you a bag of gold*"
                    )
                    player_money += 30
                    print(Fore.BLUE + Style.BRIGHT + f"<gold +30>")
                    money()
                    write(
                        "*you thanked the Farmer for the reward , \
after this you went on your way*"
                    )
                elif fight_condition == "lose":
                    player_points -= 5
                    player_Hearts -= 1
                    print(
                        Fore.RED
                        + f"<you lost a heart!> \
your hearts:{player_Hearts}"
                    )
                    write(
                        "*before you deliver the last hit to the bear,\
 the bear knock you down and the bear manage to escape*"
                    )
                    write(
                        "*you returned to the Farmer and\
informed him with what what happend*"
                    )
                    write(
                        "farmer: *sigh* thanks adventurer\
, but I think I will need\
 some proffesinals to help"
                    )
                    write("*after that you went on your way*")
        elif choice2 == "3":
            if succes <= rate3:
                print(Fore.GREEN + "<Succed!>")
                player_points += 25
                player_Wisdom += 2
                write("*you tried to tame the bear*")
                write("*surprisingly, you succes in taming the bear*")
                write(
                    "*you return to the farmer \
to inform him with what happend*"
                )
                write(
                    "*you tell the farmer about the bear and how\
 you tamed it, he looks amazed with that!*"
                )
                write("Farmer: I am very thankful to your help ,adventurer")
                write(
                    "Farmer: here is your, its not very much tho \
*he hands you a bag of gold*"
                )
                player_money += 30
                print(Fore.BLUE + Style.BRIGHT + f"<gold +30> ")
                money()
                write(
                    "*you thanked the Farmer for the reward ,\
 after this you went on your way*"
                )
            elif succes > rate3:
                print(Fore.RED + "<Failed!>")
                write("*you tried to tame the bear*")
                write(
                    "*but you couldint, and now the\
 bear is ready to attack you*"
                )
                monster_health = random.randrange(35, 45)
                monster_damege = random.randrange(10, 15)
                fight()
                if fight_condition == "win":
                    player_points += 15
                    write("*you managed to kill the bear!*")
                    write(
                        "*you returned to the farmer \
while holding the bear's head*"
                    )
                    write(
                        Fore.BLUE
                        + Style.BRIGHT
                        + f"{player_Name}: your crops \
can rest now  *you show him the bear's head* "
                    )
                    write(
                        "Farmer: I am very thankful \
to your help ,adventurer"
                    )
                    write(
                        "Farmer: here is your,although its not very much\
 *he hands you a bag of gold*"
                    )
                    player_money += 30
                    print(Fore.BLUE + Style.BRIGHT + f"<gold +30> ")
                    money()
                    write(
                        "*you thanked the Farmer for the reward ,\
after this you went on your way*"
                    )
                elif fight_condition == "lose":
                    player_points -= 5
                    player_Hearts -= 1
                    print(
                        Fore.RED
                        + f"<you lost a heart!>  \
 your hearts:{player_Hearts}"
                    )
                    write(
                        "*before you deliver the last hit to the bear,\
 the bear knock you down and the bear manage to escape*"
                    )
                    write(
                        "*you returned to the Farmer and informed him\
 with what what happend*"
                    )
                    write(
                        "farmer: *sigh* thanks adventurer, but I think\
 I will need some proffesinals to help"
                    )
                    write("*after that you went on your way*")
        elif choice2 == "4":
            write(
                "*you choosed to fight the bear face\
 to face like a strong adventurer*"
            )
            monster_health = random.randrange(35, 45)
            monster_damege = random.randrange(10, 15)
            fight()
            if fight_condition == "win":
                player_points += 15
                write("*you managed to kill the bear!*")
                write(
                    "*you returned to the farmer \
while holding the bear's head*"
                )
                write(
                    Fore.BLUE
                    + Style.BRIGHT
                    + f"{player_Name}: \
your crops can rest now\
  *you show him the bear's head* "
                )
                write("Farmer: I am very thankful to your help ,adventurer")
                write(
                    "Farmer: here is your, its not very\
 much tho  *he hands you a bag of gold*"
                )
                player_money += 30
                print(Fore.BLUE + Style.BRIGHT + f"<gold +30>")
                money()
                write(
                    "*you thanked the Farmer for the reward \
, after this you went on your way*"
                )
            elif fight_condition == "lose":
                player_points -= 5
                player_Hearts -= 1
                print(
                    Fore.RED
                    + f"<you lost a heart!>  \
 your hearts:{player_Hearts}"
                )
                write(
                    "*before you deliver the last hit to the bear,\
 the bear knock you down and the bear manage to escape*"
                )
                write(
                    "*you returned to the Farmer and \
informed him with what what happend*"
                )
                write(
                    "farmer: *sigh* thanks adventurer, but \
think I will need some proffesinals to help"
                )
                write("*after that you went on your way*")
    elif choice == "2":
        player_points -= 7
        write(
            "*you declined the farmer's request politliy\
, as it may be hard to catch the animal*"
        )
        write(
            "farmer: *sigh* looks like I need\
 to find another someone to help"
        )
        write("farmer: but if you changed your mind come talk with me ")
        write(
            "*you left the farmer and went to rest under \
some tree , as the time gets late*"
        )
        total_Agility = player_Agility + bouns_Agility
        rate = 50 + total_Agility
        succes = random.randrange(100)
        if succes <= rate:
            player_points += 3
            write("*while sleeping under the tree you hear a strange sound*")
            write(
                "*you moved quickly from your place and you found a \
huge bear hitting the tree where you wre sleeping*"
            )
        elif succes > rate:
            player_points -= 3
            write("*while sleeping under the tree you hear a strange sound*")
            write(
                "*you returned to your sleep ,but \
suddenly you take a hit from the back*"
            )
            player_Hearts -= 1
            print(
                Fore.RED
                + Style.BRIGHT
                + f"<you lost a heart!  \
 your hearts:{player_Hearts}>"
            )
            write(
                "*you stand quckliy to see what has\
 hit you, it was a huge bear!*"
            )
        total_Health = player_Health + bouns_Health
        total_Strengh = player_Strengh + bouns_Strengh
        monster_health = random.randrange(35, 45)
        monster_damege = random.randrange(10, 15)
        print("*1-fight")
        print(f"(your stats) hp:{total_Health}  strengh:{total_Strengh}")
        print(f"(bear stats) hp:{monster_health} strengh:{monster_damege}")
        print("2-run")
        choice2 = input()
        while choice2 not in ["1", "2"]:
            print("invalid input! try again!")
            print("*1-fight")
            print(f"(your stats) hp:{total_Health}  strengh:{total_Strengh}")
            print(
                f"(bear stats) hp:{monster_health}\
 strengh:{monster_damege}"
            )
            print("2-run")
            choice2 = input()
        if choice2 == "1":
            fight()
            if fight_condition == "win":
                player_points += 17
                write(
                    "*you managed to kill the bear ,but\
 the fight was so hard , so fall asleep*"
                )
                write(
                    "*in the next day, you wake up\
 and found yourself in bed*"
                )
                write("farmer: oh, you waked up")
                write("*you asked the farmer what happend the last night*")
                write(
                    "*he said that before he sleeps \
he heard a strange sound from near*"
                )
                write(
                    "farmer: and when I went to check the sound \
source I found you sleeping near the bear's corpse"
                )
                write("*you thanked the farmer for helping you*")
                write("*he comes to you and give you 15 gold*")
                write(
                    Fore.BLUE
                    + Style.BRIGHT
                    + f"{player_Name}:but I\
 didnt help you about the crops."
                )
                write(
                    "farmer: actually the animal that \
was eating my crops was the bear"
                )
                write(
                    "farmer: so, after you killed it \
, now my crops are safe"
                )
                write(
                    "*you left the farmer's house after resting for \
some time, then you left on your way*"
                )
            elif fight_condition == "lose":
                player_points -= 7
                player_Hearts -= 1
                print(
                    Fore.RED
                    + "<you lost a heart!>  \
 your hearts:{player_Hearts}"
                )
                write(
                    "*Althought you you fought well ,\
 but the bear was still standing*"
                )
                write(
                    "*you started to feel tired from \
the fight with the bear*"
                )
                write(
                    "*you took your chance and ran away from the \
bear as far as you can ,as he cant see well in the dark*"
                )
                write(
                    "*after you ran for some time you falled on the ground\
 from the exhaustion and lost your consciousness *"
                )
                write(
                    "*the next day you waked up in the morning \
after your body has rested from what happend the last time*"
                )
                write("*after that you left the place and went on your way*")
        elif choice2 == "2":
            player_points += 10
            write(
                "*you took your chance and ran away from the \
bear as far as you can ,as he cant see well in the dark*"
            )
            write(
                "*after you ran from the bear, \
you rested for the rest of the night*"
            )
            write("*after you slept for enough time , you went on your way*")


# the second town that the player will visit
if Lisa_request_town != "":
    sec_town = Lisa_request_town
    know_lisa = "yes"
else:
    sec_town = random.choice(visited_towns)
    know_lisa = "no"
    visited_towns.remove(sec_town)
# the final boss randomizing
the_disaster = random.choice(legend_creatures)


def second_town():
    global total_Health
    global total_Strengh
    global total_Agility
    global total_Dexterity
    global total_Intelligence
    global total_Wisdom
    global the_disaster
    global fight_condition
    global know_lisa
    global bouns_Agility
    global bouns_Dexterity
    global bouns_Strengh
    global bouns_Intelligence
    global weapon_stats
    global player_weapon
    global player_Intelligence
    global player_Wisdom
    global player_Dexterity
    global player_Agility
    global player_Strengh
    global player_Health
    global player_money
    global player_points
    global player_Hearts
    write(f"*after travlling for days you start to see {sec_town}*")
    write(
        "*before you enter the town the gaurds asks you to \
pay some gold as fee, you show them the adventurer's badge*"
    )
    write(
        f"*they let you enter, you arrive to {sec_town} ,\
 its more lively than your home town*"
    )
    write(
        "*you enter an inn so you can rest \
well before you continue your joureny*"
    )
    write(Fore.GREEN + "the inn owner: how can I help you?")
    write(
        "*the inn owner looks like in his twenties,\
 and he looks frindly with his warm smile*"
    )
    write(
        Fore.BLUE
        + Style.BRIGHT
        + f"{player_Name}:\
 I want a room for three nights"
    )
    write(
        Fore.GREEN
        + "the inn owner: there is \
diffrent plans you can choose from"
    )
    print("1- 20 gold for three nights")
    print("2- 40 gold for three nights and breakfast")
    print("3- 60 gold for three nights and and luxurios bath ")
    print("4- 90 gold for three nights and breakfast and and luxurios bath ")
    print(f"your gold: {player_money}")
    choice = input()
    while choice not in ["1", "2", "3", "4"]:
        print("invalid input! try again!")
        print("1- 20 gold for three nights")
        print("2- 40 gold for three nights and breakfast")
        print("3- 60 gold for three nights and and luxurios bath ")
        print(
            "4- 90 gold for three nights and\
 breakfast and and luxurios bath "
        )
        print(f"your gold: {player_money}")
        choice = input()
    while choice == "4" and player_money < 90:
        print(Fore.RED + "Money not enogh")
        print("1- 20 gold for three nights")
        print("2- 40 gold for three nights and breakfast")
        print("3- 60 gold for three nights and and luxurios bath ")
        print(
            "4- 90 gold for three nights and \
breakfast and and luxurios bath "
        )
        print(f"your gold: {player_money}")
        choice = input()
    while choice == "3" and player_money < 60:
        print(Fore.RED + "Money not enogh")
        print("1- 20 gold for three nights")
        print("2- 40 gold for three nights and breakfast")
        print("3- 60 gold for three nights and and luxurios bath ")
        print(
            "4- 90 gold for three nights and \
breakfast and and luxurios bath "
        )
        print(f"your gold: {player_money}")
        choice = input()
    while choice == "2" and player_money < 40:
        print(Fore.RED + "Money not enogh")
        print("1- 20 gold for three nights")
        print("2- 40 gold for three nights and breakfast")
        print("3- 60 gold for three nights and and luxurios bath ")
        print(
            "4- 90 gold for three nights and \
breakfast and and luxurios bath "
        )
        print(f"your gold: {player_money}")
        choice = input()
    if player_money < 20:
        cost = player_money
        player_money -= cost
        write(
            Fore.BLUE
            + Style.BRIGHT
            + f"{player_Name}:sorry but I dont have \
this much of money, is there any cheap room?"
        )
        write("*the inn owner sights and asks how much money do you have*")
        write("*you tell him its {player_money}*")
        write("*the inn owner finds a room for you with this price*")
        write(
            "*you rested for three days in the inn before\
 you return to your joureny*"
        )
        print(f"your money: {player_money}")
    else:
        if choice == "1":
            player_money -= 20
            print("<gold -20!>")
            money()
            write("*you chosse the first offer*")
            write(
                "*you rested the past three days in the inn and\
 you feel fully relaxed and ready*"
            )
            player_Hearts += 1
            write(Fore.GREEN + "<you gained a heart!>")
            write(f"your hearts : {player_Hearts}")
        elif choice == "2":
            player_money -= 40
            print("<gold -40!>")
            money()
            write("*you chosse the second offer*")
            write(
                "*you rested the past three days in the inn and\
 you feel fully relaxed and ready*"
            )
            player_Strengh += 1
            player_Agility += 1
            player_Dexterity += 1
            player_Hearts += 1
            write(Fore.GREEN + "<you gained a heart!>")
            write(f"your hearts : {player_Hearts}")
        elif choice == "3":
            player_money -= 60
            print("<gold -60!>")
            money()
            write("*you chosse the first offer*")
            write(
                "*you rested the past three days in the inn and\
 you feel fully relaxed and ready*"
            )
            player_Intelligence += 2
            player_Wisdom += 2
            player_Hearts += 1
            write(Fore.GREEN + "<you gained a heart!>")
            write(f"your hearts : {player_Hearts}")
        elif choice == "4":
            player_money -= 90
            print("<gold -90!>")
            money()
            write("*you chosse the first offer*")
            write(
                "*you rested the past three days in the inn and\
 you feel fully relaxed and ready*"
            )
            player_Strengh += 1
            player_Agility += 1
            player_Dexterity += 1
            player_Hearts += 1
            player_Intelligence += 2
            player_Wisdom += 2
            write(Fore.GREEN + "<you gained a heart!>")
            write(f"your hearts : {player_Hearts}")
    show_stats()
    write(
        "*after you rested for three days you explore\
 the city for a little bit before leaving*"
    )
    write(
        "*you went to some shops to buy you\
 a new equipment for your joureny*"
    )
    write("*you enter a shop for weapons*")
    print("1- death's dance sword  [40 gold , str +7  agi +3]")
    print("2- the collector gun [55 gold , str +15]")
    print("3- vampiric scythe [25 gold , str +5, dex +2]")
    print("4- navori daggers [60 gold ,str +8 , int +3 , dex +4]")
    print("5- hunter's crossbow [45 gold, str +20, agi -5 ,dex -3]")
    print(
        f"your weapon {player_weapon}[{weapon_stats}]\
 ----  your money {player_money}"
    )
    write("6- exit")
    choice = input()
    while (
        choice not in ["1", "2", "3", "4", "5", "6"]
        or choice == "1"
        and player_money < 40
        or choice == "2"
        and player_money < 55
        or choice == "3"
        and player_money < 25
        or choice == "4"
        and player_money < 60
        or choice == "5"
        and player_money < 45
    ):
        print("invalid input! try again!")
        print("1- death's dance sword  [40 gold , str +7  agi +3]")
        print("2- the collector gun [55 gold , str +15]")
        print("3- vampiric scythe [25 gold , str +5, dex +2]")
        print("4- navori daggers [60 gold ,str +8 , int +3 , dex +4]")
        print("5- hunter's crossbow [45 gold, str +20, agi -5 ,dex -3]")
        print(f"your weapon {player_weapon}[{weapon_stats}]")
        write("6- exit")
        choice = input()
    if choice == "1":
        player_weapon = "death's dance sword"
        weapon_stats = "str +7  agi +3"
        print("<gold -40>")
        player_money -= 40
        bouns_Agility = 3
        bouns_Strengh = 7
        write(f"*you bought {player_weapon}!  <{weapon_stats}>*")
        write("*after you bought a new weapon you left the shop*")
    elif choice == "2":
        player_weapon = "the collector gun"
        weapon_stats = "str +15"
        print("<gold -55>")
        player_money -= 55
        bouns_Strengh = 15
        write(f"*you bought {player_weapon}!  <{weapon_stats}>*")
        write("*after you bought a new weapon you left the shop*")
    elif choice == "3":
        player_weapon = "vampiric scythe"
        weapon_stats = "str +5, dex +2"
        print("<gold -35>")
        player_money -= 35
        bouns_Strengh = 5
        bouns_Dexterity = 2
        write(f"*you bought {player_weapon}!  <{weapon_stats}>*")
        write("*after you bought a new weapon you left the shop*")
    elif choice == "4":
        player_weapon = "navori daggers"
        weapon_stats = "str +8 , int +3 , dex +4"
        print("<gold -60>")
        player_money -= 60
        bouns_Strengh = 8
        bouns_Intelligence = 3
        bouns_Dexterity = 4
        write(f"*you bought {player_weapon}!  <{weapon_stats}>*")
        write("*after you bought a new weapon you left the shop*")
    elif choice == "5":
        player_weapon = "hunter's crossbow"
        weapon_stats = "str +20, agi -5 ,dex -3"
        print("<gold -45>")
        player_money -= 45
        bouns_Strengh = 20
        bouns_Agility = -5
        bouns_Dexterity = -3
        write(f"*you bought {player_weapon}!  <{weapon_stats}>*")
        write("*after you bought a new weapon you left the shop*")
    elif choice == "6":
        write("*you didnt buy any weapon as you like the weapon you have*")
    if know_lisa == "yes":
        write("*before you continue walking you , you found lisa's shop!*")
        write("*you enter Lisa's shop*")
        write(Fore.MAGENTA + "Lisa: look who came again")
        write(
            Fore.BLUE
            + Style.BRIGHT
            + f"{player_Name}:but how,\
 your shop was in another town"
        )
        write(
            Fore.MAGENTA
            + "Lisa: this lady know some old tricks. beside this, \
wasn't you going to buy some thing for your joureny?"
        )
        write(Fore.MAGENTA + "Lisa: take a look at theese")
    elif know_lisa == "no":
        write("*before you continue walking you , you found a strange shop*")
        write("*you enter the shop*")
        write(
            Fore.MAGENTA
            + "Lisa: hello adventurer, I am Lisa, the owner \
of this magical shop, how can I help you?"
        )
        write(
            Fore.BLUE
            + Style.BRIGHT
            + f"{player_Name}: I want to buy some \
thing that can help me in my joureny"
        )
        write(Fore.MAGENTA + "Lisa: then, take a look at theese")
    if player_money >= 30:
        print("1-Strengh potion <30 gold , str +5>")
        print("2-Agility potion <30 gold , agi +5>")
        print("3-Dexterity potion <30 gold , dex +5>")
        print("4-Intelligence potion <30 gold , int +5>")
        print("5-Wisdom potion <30 gold , wis +5>")
        print("6-health potion <30 gold , hp +5>")
        print("7-dont buy anything")
        choice = input()
        while choice not in ["1", "2", "3", "4", "5", "6", "7"]:
            print("invalid input! try again!")
            print("1-Strengh potion <30 gold , str +5>")
            print("2-Agility potion <30 gold , agi +5>")
            print("3-Dexterity potion <30 gold , dex +5>")
            print("4-Intelligence potion <30 gold , int +5>")
            print("5-Wisdom potion <30 gold , wis +5>")
            print("6-health potion <30 gold , hp +5>")
            print("7-dont buy anything")
            choice = input()
        if choice == "1":
            player_money -= 30
            money()
            write("*you bought the Strengh potion and then you drank it*")
            player_Strengh += 5
            print("<str +5!>")
            write(f"your Strengh:{player_Strengh}")
        elif choice == "2":
            player_money -= 30
            money()
            write("*you bought the Agility potion and then you drank it*")
            player_Agility += 5
            print("<agi +5!>")
            write(f"your Agility:{player_Agility}")
        elif choice == "3":
            player_money -= 30
            money()
            write("*you bought the Dexterity potion and then you drank it*")
            player_Dexterity += 5
            print("<dex +5!>")
            write(f"your Dexterity:{player_Dexterity}")
        elif choice == "4":
            player_money -= 30
            money()
            write("*you bought the Intelligence potion and then you drank it*")
            player_Intelligence += 5
            print("<int +5!>")
            write(f"your Intelligence:{player_Intelligence}")
        elif choice == "5":
            player_money -= 30
            money()
            write("*you bought the Wisdom potion and then you drank it*")
            player_Wisdom += 5
            print("<wis +5!>")
            write(f"your Wisdom:{player_Wisdom}")
        elif choice == "6":
            player_money -= 30
            money()
            write("*you bought the health potion and then you drank it*")
            player_Health += 5
            print("<hp +5!>")
            write(f"your hp:{player_Health}")
        elif choice == "7":
            write(
                "*you think its better to save\
 your money for something else*"
            )
    else:
        write(
            "*you told 'Lisa' that you dont \
enough money to buy any thing*"
        )
    write("*before you leave the shop, 'Lisa calls you'*")
    write(Fore.MAGENTA + "Lisa: I almost forget,take this")
    write(Fore.MAGENTA + Style.DIM + "<+strange small cyan crystal>")
    player_inventory.append("small cyan crystal")
    write(Fore.BLUE + Style.BRIGHT + f"{player_Name}:what is this crystal?")
    write(
        Fore.MAGENTA
        + "Lisa: some stranger with a cloack came to\
 the shop and tell me to give it to you"
    )
    write(Fore.MAGENTA + "Lisa: so honestly I dont know what it do")
    write("*you inspect the strange crystal with your hands*")
    write(
        Fore.BLUE
        + Style.BRIGHT
        + f"{player_Name}:but \
why me and who is that person?"
    )
    write(Fore.MAGENTA + "Lisa: I couldint know if its a man or women ")
    write(Fore.MAGENTA + "Lisa: but if Iam not \
mistaken he whispered his name")
    write(
        Fore.MAGENTA
        + "Lisa: I think his name was 'D#a!@$a%' "
    )
    print("")
    write("*before hearing the name you feel strong pain in your head*")
    write(Fore.MAGENTA + f"Lisa:adventurer! are you okay?")
    write("*the pain has gone now*")
    write(
        Fore.BLUE
        + Style.BRIGHT
        + f"{player_Name}:I am okay,\
 but can you say its name again? "
    )
    write("*lisa tried to say the name but the pain comes again*")
    write(
        Fore.MAGENTA
        + "Lisa: I think its some kind \
of information restrictions magic"
    )
    write(
        Fore.MAGENTA
        + "Lisa: which means that\
 not everyone can know his name"
    )
    write("*you thanked 'lisa' for the information and left the shop*")
    write("*you still holding the crystal and wonder what is it's use*")
    print("1-keep the crsytal  2-get rid of it")
    choice = input()
    while choice not in ["1", "2"]:
        print("invalid input! try again!")
        print("1-keep the crsytal  2-get rid of it")
        choice = input()
    if choice == "1":
        write("*you decided to keep the crystal as it might be useful*")
    else:
        player_inventory.remove("small cyan crystal")
        write("*you throwed the crystal in some bin and went on your way*")
    write(
        "*you continue walking in the town until\
 you found the notice board*"
    )
    write("*its a board that you can find missions in it*")
    write(
        "*there is a one in every town ,but the one\
 in your town didnt have interesting missions*"
    )
    write("*there is one mission that catched your attintion*")
    write(
        "*its a request from the special forces of\
 this town , knights of favonius*"
    )
    write(
        "*it says that they need some adventurers \
for guarding some buildings*"
    )
    write(
        "*after you read it, you went the place \
as it writen in the request*"
    )
    write(
        "*you found a one of the knights, he was tall with\
 brown short hair and he looks 18 *"
    )
    write(
        Fore.BLUE
        + Style.BRIGHT
        + f"{player_Name}:I came\
 here for the request of guarding"
    )
    write("*the knight was completely surprised*")
    write(
        Fore.RED
        + Style.BRIGHT
        + "?????: then please complete\
 this form while I go check something"
    )
    write(
        "*you completed as the knight said , you look around\
 you but you dont see anu adventruer beside you*"
    )
    write("*finally the knight came but there is someone else with him*")
    write(
        Fore.RED
        + Style.BRIGHT
        + "?????: sorry if I didnt \
introduce myself ,adventurer"
    )
    write(Fore.RED + Style.BRIGHT + "Thoma: I am thoma a new recruit here")
    write(
        Fore.YELLOW
        + Style.BRIGHT
        + "Jean: and I am Jean the grandmaster\
 of knight of favonius"
    )
    write(
        Fore.BLUE
        + Style.BRIGHT
        + f"{player_Name}:I \
am {player_Name} an adventurer\
, so where is the place that we will guard?"
    )
    write(Fore.YELLOW + Style.BRIGHT + "Jean: then follow me ")
    write(
        "*you followed jean, you arrived to an old\
 building, its an orphanage!*"
    )
    write(
        "*you continue walking with jean inside the \
building ,you see many kids playing around*"
    )
    write("*you entered an office, you take a seat*")
    write(
        Fore.YELLOW
        + Style.BRIGHT
        + "Jean: I know you might \
have a lot of quistions so feel free to ask"
    )
    write(
        Fore.BLUE
        + Style.BRIGHT
        + f"{player_Name}:why \
would we guard an orphanage?"
    )
    write(
        Fore.YELLOW
        + Style.BRIGHT
        + "Jean: we discoverd that under\
 the bulding there some kind of Artifact"
    )
    write(
        Fore.YELLOW
        + Style.BRIGHT
        + "Jean: we are afraid some criminals \
 try to destroy the building"
    )
    write(
        Fore.BLUE
        + Style.BRIGHT
        + f"{player_Name}: so \
they can steal the Artifact"
    )
    write("*'Jean' nodded and continued talking*")
    write(
        Fore.YELLOW
        + Style.BRIGHT
        + "Jean: the orphanage \
was built by 'Alice' the legendry explorer"
    )
    write(
        "*you remember hearing stories about 'Alice' \
and how she explored the whole continent*"
    )
    write(
        Fore.YELLOW
        + Style.BRIGHT
        + "Jean: she built it to make sure \
that orphans will have a place for them"
    )
    write(
        Fore.YELLOW
        + Style.BRIGHT
        + "Jean: there is another \
building constracted so we will move the orphanage to the new building"
    )
    write(
        Fore.BLUE
        + Style.BRIGHT
        + f"{player_Name}: what\
 time it will take to finish the process?"
    )
    write(
        Fore.YELLOW
        + Style.BRIGHT
        + "Jean: it will \
take about two days from now"
    )
    write(
        Fore.YELLOW
        + Style.BRIGHT
        + "Jean: all your job is to guard the \
place while we move every thing to the new building"
    )
    write(
        "*you accepted the request as you dont have any thing to do in\
 the next two days*"
    )
    write(
        "*you hear the door opens and see a \
kid entering the office quickly*"
    )
    write(Fore.RED + "????: jean master! look at my new draw")
    write(
        Fore.YELLOW
        + Style.BRIGHT
        + "Jean: its beautiful 'klee', but can \
you play with the other kids until I finsh"
    )
    write("*the kid nodded and outs from the room*")
    write(
        Fore.YELLOW
        + Style.BRIGHT
        + "Jean: the kid you saw now is 'klee' \
she is Alice's daughter, she is 10 "
    )
    write(Fore.BLUE + Style.BRIGHT + f"{player_Name}: but why she is here?")
    write(
        Fore.YELLOW
        + Style.BRIGHT
        + "Jean: 'Alice' left her with us , and she\
 come here usually to play with other kids"
    )
    write(
        Fore.YELLOW
        + Style.BRIGHT
        + "Jean: there is an empty room \
you can rest in till tomorow"
    )
    if "Lisa's envelope" in player_inventory:
        player_inventory.remove("Lisa's envelope")
        write(
            Fore.BLUE
            + Style.BRIGHT
            + f"{player_Name}: before I \
leave please take this"
        )
        write("*you gave her the envolpe that lisa gave you*")
        write("*she read it, after she read it she smiles*")
        write(
            Fore.YELLOW
            + Style.BRIGHT
            + f"Jean: thanks '{player_Name}' \
for delivering me the envolpe"
        )
        write(Fore.YELLOW + Style.BRIGHT + "Jean: \
please take this as a reward")
        print(Fore.BLUE + Style.BRIGHT + "<gold + 20>")
        money()
    write("*after that , you went to the room and and slept*")
    write("...")
    write("*you wake up in the next day to someone knocking your door*")
    write(
        "*As soon as the door opens you see a bunch of kids \
running after each other!*"
    )
    write(
        "*after the kids ran they left the room and you see \
'thoma' enter the room*"
    )
    write(
        Fore.RED
        + Style.BRIGHT
        + "Thoma: I wish you \
had a good sleep , and sorry for the mess"
    )
    write(
        Fore.BLUE
        + Style.BRIGHT
        + f"{player_Name}: its no problem\
, shall I begin my job now?"
    )
    write(
        "*'Thoma' tells you that you are going to walking in \
all the building*"
    )
    write(
        "*he tells you that if you see any suspicious activity\
 that I must tell Jean master*"
    )
    write("*you started walking in the building for the whole day*")
    write(
        "*you leave the building for a minute to take a break,\
 but you see a dark figure but it disappeard quickly!*"
    )
    print("1-run after the figure  2-tell 'Jean'  3-do nothing")
    choice = input()
    while choice not in ["1", "2", "3"]:
        print("invalid input! try again!")
        print("1-run after the figure  2-tell 'Jean'  3-do nothing")
        choice = input()
    if choice == "1":
        player_points += 8
        write("*you started running after the figure!*")
        write(
            "*but after runnig for a while you \
lose him in a crowd of people*"
        )
        total_Agility = player_Agility + bouns_Agility
        rate = 35 + total_Agility
        succes = random.randrange(100)
        print(f"1-try to catch him<{rate}%>  2-return to the building")
        choice2 = input()
        while choice2 not in ["1", "2"]:
            print("invalid input! try again!")
            print(f"1-try to catch him<{rate}%>  2-return to the building")
            choice2 = input()
        if choice2 == "1":
            write("...")
            if succes <= rate:
                player_points += 12
                write(Fore.GREEN + "<Succed!>")
                write(
                    "*you manage to catch the figure it \
was man with some mask*"
                )
                write("*you drag him to some dark corner in street*")
                write(
                    Fore.BLUE
                    + Style.BRIGHT
                    + f"{player_Name}: Who are you?!\
 and who are you working for?!"
                )
                write("*before he says anything he falls dead!*")
                write(
                    "*he killed himself so you cant \
take any information from him*"
                )
                player_money += 25
                write(
                    "*you searched his corpse but you \
didnt find any important thing*"
                )
                write("*you just found 25 gold with him*")
                print(Fore.BLUE + Style.BRIGHT + "<gold +25>")
                money()
                write("after this you return to the building")
            elif succes > rate:
                player_points += 2
                write(Fore.RED + "<Failed!>")
                write("*you tried to catch him but you couldint*")
                write("*you return to the building*")
            write("*after that you inform 'Jean' with what happend*")
        elif choice2 == "2":
            player_points += 5
            write(
                "*you returned as it might be a trap and \
informed 'Jean with what you saw'*"
            )
    elif choice == "2":
        player_points += 5
        write("*it looked very suspicious to you *")
        write(
            "*after you returned to the building you \
inform 'Jean' with what you saw*"
        )
    elif choice == "3":
        player_points -= 3
        write("*you didnt respond to it as it might be your imagine*")
        write("*you returned to the building to complete your job*")
    write(
        "*after you completed your job for \
today you went to your room to sleep*"
    )
    write("...")
    write(
        "*you wake to some noise near you and suddenly you see \
someone jump into your stomch*"
    )
    write("*you hear some laughs near you after you get out off your bed*")
    write("*you see it was 'Klee' and the other kids*")
    write("*you asked them for thier names*")
    write(
        "*thier names were 'Diona', 'Ray', 'Ema' and 'Norman'\
, 'Norman' was older one of them he was 12*"
    )
    write("*you played with them little bit, you pretended*")
    write(
        "*they laugh and run away, you get ready to start your\
 job for today*"
    )
    write("*you start walking in the building like yesterday*")
    write("*you see the kids playing every where , they are so energetic*")
    write("*it seems that the orphanage is there real home*")
    write("*you complete walking in building *")
    write(Style.BRIGHT + "*suddenly, you hear some kids shouting!*")
    write("*you called 'Jean' and 'Thoma'! *")
    write(
        "*but the workers in the building tell you that they are in the \
headquarter of the favonius*"
    )
    write("*you hurry to see what is happening down*")
    write(
        "*you see some masked men in enterancce of the building and\
 one of them is holding 'Diona'*"
    )
    write(
        "*with your high skill you manage to\
 hit him and get 'Diona' from him*"
    )
    write(f"Diona: thanks {player_Name}!")
    write(
        Fore.BLUE
        + Style.BRIGHT
        + f"{player_Name}: \
All of you get inside the building!"
    )
    write("*you get ready to enter a fight with these mask men*")
    total_Health = player_Health + bouns_Health
    total_Strengh = player_Strengh + bouns_Strengh
    monster_health = random.randrange(30, 65)
    monster_damege = random.randrange(25, 35)
    print("1- fight")
    print(f"(your stats) hp:{total_Health}  strengh:{total_Strengh}")
    print(f"(masked men stats) hp:{monster_health} strengh:{monster_damege}")
    print("2- defend the building")
    choice = input()
    while choice not in ["1", "2"]:
        print("invalid input! try again!")
        print("1- fight")
        print(f"(your stats) hp:{total_Health}  strengh:{total_Strengh}")
        print(
            f"(masked men stats) hp:\
{monster_health} strengh:{monster_damege}"
        )
        print("2- defend the building")
        choice = input()
    if choice == "1":
        fight()
        if fight_condition == "win":
            player_points += random.randrange(10, 15)
            write(
                "*with your high skill, you manage to defet most of \
them and they start to retreat*"
            )
            write("thier Leader: its just the beginging!")
            write(
                "*althought they lost but thier\
 was hidden smile from them*"
            )
            write("*it seems that there is something wrong*")
        elif fight_condition == "lose":
            player_points += random.randrange(1, 5)
            write(
                "*you lost to thier numbers, but \
strangely they started to retreat*"
            )
            write("thier Leader: its just the beginging!")
            write("*it seems that there is something wrong*")
    elif choice == "2":
        write("*you taked a defending position*")
        write("*you maked sure that no one will enter the building*")
        write(
            "*they start to feel tiered but \
strangely they started to retreat*"
        )
        write("thier Leader: its just the beginging!")
        write("*it seems that there is something wrong*")
    write("*you entered the building to make sure that everyone is safe*")
    write(
        "*you told the workers in the building to \
make sure that the kids are safe*"
    )
    write("*you called 'Norman', and he comes quickly to you*")
    write(
        Fore.BLUE
        + Style.BRIGHT
        + f"{player_Name}: 'Norman' I want \
you to go to the headquarter of the favonius"
    )
    write(
        Fore.BLUE
        + Style.BRIGHT
        + f"{player_Name}: tell them \
that the orphanage is in danger!"
    )
    write("*he went as soon as you finish your talk, but after two minutes*")
    write("*the building shakes hard and you hear some explotion!*")
    write("*no time the fire starts to spread fast in the building*")
    write(
        "*you made all the kids and the workers leave the \
building fast, but 'Klee' isnt here!*"
    )
    write(
        Fore.RED
        + "*you hurried to the on fire building , you still\
 searching for her and the building is collapsing!*"
    )
    write(
        Fore.BLUE
        + Style.BRIGHT
        + f"{player_Name}\
:Klee! Klee! where are you!? "
    )
    write(Fore.RED + "*finally you found her but she was unconscious!*")
    write(
        Fore.RED
        + "*you carry her and start running to exit! \
you will not make it!*"
    )
    write(
        Fore.RED
        + "*the building collapse and\
 before the ceiling crash you *"
    )
    write(Fore.RED + "*you throw 'Klee' to the exit and make it!*")
    write(
        Fore.RED
        + "*but the building collapse on you and \
the ceiliing falls over you!*"
    )
    if "small cyan crystal" in player_inventory:
        player_points += 60
        write("*but suddenly, the small crystall start shining*")
        write(
            "*the crystall freeze you with strange\
 ice that looks like crystall*"
        )
        write(
            "*it protects from the falling building, but you\
 start feelling dazzy and fall asleep*"
        )
        text = "....."
        for n in range(3):
            for i in text:
                print(i, end="")
                time.sleep(0.5)
            print("")
        write(
            Fore.BLUE
            + Style.BRIGHT
            + "<all stats incresed\
 +3 !> <you gained a heart!>"
        )
        player_Hearts += 1
        player_Health += 10
        player_Strengh += 3
        player_Agility += 3
        player_Intelligence += 3
        player_Dexterity += 3
        player_Wisdom += 3
        show_stats()
        write(
            Style.DIM
            + "you open your eyes and found\
 your self in beutiful place"
        )
        write(
            Style.DIM
            + "it has so many peaple \
and gardens, but in a seconds"
        )
        write(
            Style.DIM
            + "all of this is in fire,destruction and death \
,its so horrible to describe"
        )
        write(Style.DIM + "you start realizing that you are in dream")
        write(Style.DIM + "you start to see someone talking with you")
        print("")
        write(
            Style.DIM
            + Fore.BLUE
            + Back.BLACK
            + "D̷̶̮͖͎̎͐̄́̏̍̒͂̓̆͒à̶̷̢͎͔̞̳̘̦̈́͂̓͒̽͌́͗̇̕̚̕ͅi̷̵̧̢̻̭̝̺̼͇̙̰̳̦̣͇̓́͐͂̆̌͗͋̆̆͂͆̓͒n̷̶̢̰̩̠̦̪̙͒̈͒̑̀̑͛̀̑̉͑̑͒̈́̕̕s̶̷̨̛̩̗̖̩͚̗͈̗͔̳̞̭̩̬̩̘̍̓̓̇͗͒͊̔͛̈́̀̈́̄̓̓l̴̸̟̟̖̹͎͚͙̼̬͙͓̺̬̘̬̉͂̉̉̾̅͑̂̓͘͜͝ͅe̴̷̢̢̟̗̣̝̮͚̭̞̳̘̦̊̒͊̾̓́͗̇͝i̷̷̧̢̨̻̭̝̺̼̻̓́͐͂́̓͒͌͠f̸̜͈͕̩̈́͛: !%^@#@$ is what happend to $^&@#$& #%$^#@ "
        )
        print("")
        write(Style.DIM + "you cant hear him well")
        print("")
        write(
            Fore.BLUE
            + Style.BRIGHT
            + f"{player_Name}:who are you and what is this place?"
        )
        print("")
        write(
            Style.DIM
            + Fore.BLUE
            + Back.BLACK
            + "D̷̶̮͖͎̎͐̄́̏̍̒͂̓̆͒à̶̷̢͎͔̞̳̘̦̈́͂̓͒̽͌́͗̇̕̚̕ͅi̷̵̧̢̻̭̝̺̼͇̙̰̳̦̣͇̓́͐͂̆̌͗͋̆̆͂͆̓͒n̷̶̢̰̩̠̦̪̙͒̈͒̑̀̑͛̀̑̉͑̑͒̈́̕̕s̶̷̨̛̩̗̖̩͚̗͈̗͔̳̞̭̩̬̩̘̍̓̓̇͗͒͊̔͛̈́̀̈́̄̓̓l̴̸̟̟̖̹͎͚͙̼̬͙͓̺̬̘̬̉͂̉̉̾̅͑̂̓͘͜͝ͅe̴̷̢̢̟̗̣̝̮͚̭̞̳̘̦̊̒͊̾̓́͗̇͝i̷̷̧̢̨̻̭̝̺̼̻̓́͐͂́̓͒͌͠f̸̜͈͕̩̈́͛: %*#@%$ will *$*@%#$ everything in time "
        )
        print("")
        write(
            Style.DIM
            + Fore.BLUE
            + Back.BLACK
            + "D̷̶̮͖͎̎͐̄́̏̍̒͂̓̆͒à̶̷̢͎͔̞̳̘̦̈́͂̓͒̽͌́͗̇̕̚̕ͅi̷̵̧̢̻̭̝̺̼͇̙̰̳̦̣͇̓́͐͂̆̌͗͋̆̆͂͆̓͒n̷̶̢̰̩̠̦̪̙͒̈͒̑̀̑͛̀̑̉͑̑͒̈́̕̕s̶̷̨̛̩̗̖̩͚̗͈̗͔̳̞̭̩̬̩̘̍̓̓̇͗͒͊̔͛̈́̀̈́̄̓̓l̴̸̟̟̖̹͎͚͙̼̬͙͓̺̬̘̬̉͂̉̉̾̅͑̂̓͘͜͝ͅe̴̷̢̢̟̗̣̝̮͚̭̞̳̘̦̊̒͊̾̓́͗̇͝i̷̷̧̢̨̻̭̝̺̼̻̓́͐͂́̓͒͌͠f̸̜͈͕̩̈́͛: but for now, #%!@ are waiting for you"
        )
        print("")
        write("*after that the dream end and you wake up*")
        write(
            "*you found yourself sleeping in bed, you dont know we \
are you, but there is someone sitting next you*"
        )
        write(Fore.BLUE + Style.BRIGHT + f"{player_Name}: where am I?")
        write(
            "*the guy looks at you with amazed look, then he starts\
 crying, then he wipes his tears*"
        )
        write(Fore.WHITE + "Norman: finally.. you are awake, Traveller")
        write(
            "*you ask him what happend after the \
building has been destroyed*"
        )
        write(
            "*he tells you that after 'Jean' and\
 the other knights has come*"
        )
        write(
            "*the building has already collapsed ,but fortunately,\
 all  kids were safe*"
        )
        write(
            Fore.WHITE
            + "Norman: when we tried to find you we found \
you in a strange crystall"
        )
        write(
            Fore.WHITE
            + "Norman: after we get you out of the place, the \
crystall has disappeared, but you were sleeping"
        )
        write(
            Fore.BLUE
            + Style.BRIGHT
            + f"{player_Name}: and how\
 long I was sleeping?"
        )
        write(Fore.WHITE + "Norman: it was five years since you were sleeping")
        write(
            "*after you heared 'Norman' you was \
shocked. five years!?. that is insane*"
        )
        write(
            "*that explain why you didnt \
recognise 'Norman' in the first place*"
        )
        write(
            Fore.BLUE
            + Style.BRIGHT
            + f"{player_Name}: but where are we\
 now? and where is the others"
        )
        write("*Before he speaks , some one enter the room*")
        write(Fore.RED + "Klee: Norman, Jean master is calling you")
        write(
            "*its 'Klee' and the other kids, they are shocked when \
they see you awake*"
        )
        write(
            "*they crying from happines, after they calmed down they \
tell you to go to master 'Jean'*"
        )
        write(
            "*you all go to Jean's office , \
you and 'Norman' enter the room*"
        )
        write(
            "*you see Jean sitting and there is also middle aged man with \
little white hair and an elf women with large witch-like hat*"
        )
        write(
            "*you didnt recognise who they\
 are but you and Norman' taked a seat*"
        )
        write(
            Fore.WHITE
            + Style.BRIGHT
            + "?????: so you are the traveller who \
saved the orphanage that 'Jean' told me about"
        )
        write(
            "*you nodded, and he continue talking, howerver, you\
 still dont know who is he*"
        )
        write(
            Fore.WHITE
            + Style.BRIGHT
            + "Varka: I am Vraka, the leader\
 and the founder of knight of favonius"
        )
        write(
            Fore.WHITE
            + Style.BRIGHT
            + "Varka: I was in exploration \
mission so it might be your first time to see me"
        )
        write(
            "*'Varka' tells you that 'Jean' was managing the knights\
 while he wasnt there*"
        )
        write(
            "*he says that he came from his exploration mission after\
 3 Years of the orphanage accident*"
        )
        write(
            Fore.WHITE
            + Style.BRIGHT
            + "Varka: as a reward for your heroic\
act in saving the kids from the accdient"
        )
        write(
            Fore.WHITE
            + Style.BRIGHT
            + "Varka: I gave you the \
'Honorary knight'title and you can join the knights of favonius"
        )
        write("*he also gave you a bag of gold*")
        write(Fore.BLUE + Style.BRIGHT + "<100+  gold>")
        player_money += 100
        write("*you thaked 'Varka' for his generosity*")
        write(
            Fore.BLUE
            + Style.BRIGHT
            + "Varka: there is also someone\
 here who wants to thank you"
        )
        write(
            "*you looks to the lady with the hat, from her \
appearance she looks like Klee*"
        )
        write(
            Fore.RED
            + Style.BRIGHT
            + "?????: I dont think I \
will need to introduce myself"
        )
        write(Fore.RED + Style.BRIGHT + "Alice: I am Alice, Klee's mother")
        write("*you are surprised!the legendry explorer 'Alice'!*")
        write(
            Fore.RED
            + Style.BRIGHT
            + "Alice: I wanted to thank \
you traveller for saving my daughter"
        )
        write(
            Fore.RED
            + Style.BRIGHT
            + "Alice: so as a thanks from me I \
will teach you some skils that might help you in your joureny"
        )
        write(
            Fore.RED + Style.BRIGHT + "Alice: I will be\
 waiting you down in the garden"
        )
        write(
            "*'Alice' leaves the room but you still wants to\
 know what happened in the last five years*"
        )
        write(
            Fore.BLUE
            + Style.BRIGHT
            + f"{player_Name}: so, what happened \
in the last five years?"
        )
        write("*after you finished your sentence all of them are gloomy*")
        write(
            Fore.YELLOW
            + Style.BRIGHT
            + "Jean: *sigh* , it will takes too \
long to tell you, so take a seat"
        )
        write(
            "*'Jean' tells you that in the last five years the numbers \
of adventurers that die has greatly increased*"
        )
        write(
            "*and the number of adventurers has been low ,and you are\
 from the last adventurers*"
        )
        write("*peaple start calling them 'Travellers'*")
        write(
            "*and the last year the number of monsters has increased \
and it becoming more dangerous*"
        )
        write(
            "*and from two months some explorers say that one of the \
legendry creatures has awakened*"
        )
        write(
            "*they are not sure which one of them but they legendry\
 creatures are*"
        )
        write("*the Dragon, the Phonex, the Nine-Tailed fox and the Hydra*")
        write(
            "*there is stories that these creatures hated people for\
 a long time*"
        )
        write("*and one of them will wake and destroy the world*")
        write(
            Fore.BLUE
            + Style.BRIGHT
            + f"{player_Name}: but how can \
we stop them"
        )
        write(
            Fore.YELLOW
            + Style.BRIGHT
            + "Jean:for now we can't but \
still working for a solution"
        )
        write(
            Fore.WHITE
            + Style.BRIGHT
            + f"Varka: so {player_Name} are \
you sure that you still want to be traveller?"
        )
        write(
            Fore.WHITE
            + Style.BRIGHT
            + "Varka: you can join the \
knights if you wanted"
        )
        write(
            "*you are too confused after you heared this \
mush information*"
        )
        write(
            Fore.BLUE
            + Style.BRIGHT
            + f"{player_Name}: just \
gave me time to think about it"
        )
        write("*you opened the door and left*")
        write(
            "*after that you went down to the garden ,\
'Alice' was waiting for you*"
        )
        write("*you started Alice's training*")
        cooldown()
        print(Fore.BLUE + Style.BRIGHT + "<str +3  int +3  dex +3>")
        player_Strengh += 3
        player_Intelligence += 3
        player_Dexterity += 3
        show_stats()
        write(
            "*after 'Alice' trained you for six hours its \
the night time*"
        )
        write(
            Fore.RED
            + Style.BRIGHT
            + "Alice: you learned so fast,\
 you are not a travller from nowhere"
        )
        write(
            "*you thanked 'Alice' for the training ,\
 you went to your room to sleep*"
        )
        write("...  in the next day")
        write("*you meet with 'Varka' and 'Jean'*")
        write(
            Fore.WHITE
            + Style.BRIGHT
            + f"Varka: so what will\
 be you your choice ,{player_Name}"
        )
        print("1-I will still be a 'Traveller'")
        print("2-I will join the knight of favonius")
        write("3-I will quit being an adventurer")
        choice = input()
        while choice not in ["1", "2", "3"]:
            print("invalid input! try again!")
            print("1-I will still be a 'Traveller'")
            print("2-I will join the knight of favonius")
            print("3-I will quit being an adventurer")
            choice = input()
        if choice == "1":
            player_points += 20
            write(
                "*you told 'Varka' that you will not change your \
mind on being a Traveller, he respects your choice*"
            )
            write(
                "*you pack your things and left the knights after\
 you said goodbye to all of them*"
            )
            write(
                "*you left the town thinking about what will\
 you do about the disaster*"
            )
        elif choice == "2":
            player_points += 35
            write(
                "*you tell 'Varka' that you will join the \
knights, he respects your choice*"
            )
            write(
                "*after you joined the knights you trained \
hard with other knights*"
            )
            write(
                f"*your days waas nearly the same, just training to be ready\
 to the {the_disaster}, the legendry creature*"
            )
            write(
                "*after 6 months, knights of favonius with the help from \
other last Travellers*"
            )
            write(f"*you all managed to kill the {the_disaster}!*")
            write(
                "*but you have died in the battle and 'Varka' \
has lost his left arm*"
            )
            write(
                f"*sadly, the {the_disaster} \
has already destroyed 3 main town*"
            )
            write("*too many has died but at least some are still alive*")
            player_Hearts = 0
        elif choice == "3":
            player_points -= 25
            write(
                "*you told 'Varka' that you will quit being \
an adventurer, he respects your choice*"
            )
            write(
                "*you started packing your things to leave, after \
two days you return to your home town*"
            )
            write(
                "*you return to your family who thought that some \
thing bad happend to you as you disappeared for five years*"
            )
            write(
                "*you live a calm life with your family, but this \
wasnt for too long*"
            )
            write(
                "*the legendry creature that 'Varka' told you about \
started to make his moves after 4 months*"
            )
            write(
                f"*it was the {the_disaster}, one night it attacks \
town and destroy 80 percent of it*"
            )
            write("sadly, you and your family died in his attack")
            player_Hearts = 0
    else:
        player_points += 40
        write("you...")
        write("..died")
        write("you were crashed by the building")
        write("but fortunately, all  kids were safe")
        write(
            "'Norman return with 'Jean' and the other\
 knights but it was too late for you"
        )
        write(
            "after they found your body, they make \
a speacial funeral for you"
        )
        write("and they make a statue honoring you for saving kids's lifes")
        write("and your known in the city with")
        write(Style.BRIGHT + f"*{player_Name}, the kids savior *")
        player_Hearts = 0


# two events before the disaster
# event 7 (in total) : bennet
def event7():
    global player_Hearts
    global player_Name
    global player_money
    global fight_condition
    global player_points
    global total_Health
    global total_Strengh
    global monster_health
    global monster_damege
    write(
        "*while you walking in a long medow, you see a \
carriage being attacked from some bandits*"
    )
    write("Bandits: Give us all you have!")
    write("*people in the carriage is calling for help*")
    total_Health = player_Health + bouns_Health
    total_Strengh = player_Strengh + bouns_Strengh
    monster_health = random.randrange(40, 65)
    monster_damege = random.randrange(20, 35)
    print("1-fight the bandits and help the people")
    print(f"(your stats) hp:{total_Health}  strengh:{total_Strengh}")
    print(f"(bandits stats) hp:{monster_health} strengh:{monster_damege}")
    write("2-leave them alone")
    choice = input()
    while choice not in ["1", "2"]:
        print("invalid input! try again!")
        print("1-fight the bandits and help the people")
        print(f"(your stats) hp:{total_Health}  strengh:{total_Strengh}")
        print(f"(bandits stats) hp:{monster_health} strengh:{monster_damege}")
        print("2-leave them alone")
        choice = input()
    if choice == "1":
        player_points += 10
        write(Fore.BLUE + Style.BRIGHT + f"{player_Name}:\
 hey! leave them alone")
        write("*the bandits charges at you and you enter a fight with them*")
    elif choice == "2":
        player_points -= 15
        write("*you walk like you didnt see anything, but they notice you*")
        write("*the bandits charges at you and you enter a fight with them*")
    fight()
    if fight_condition == "win":
        player_points += random.randrange(15, 20)
        if bennet_job == "adventurer":
            write(
                "*you are winning the fight against them but \
them stealth and try to hit you from a blind spot*"
            )
            write(
                "*but some man appear , he protect you and \
finish the last few bandits*"
            )
            write(
                Fore.RED
                + "Bennet: bennet has \
appeared and no need to fear!"
            )
            write(
                "*Bennet! isnt this the name of the kid that tried to\
 steal the food? 5 years have passed!*"
            )
            write(
                "*when 'Bennet' looks at you, he is surprised as he\
 instantly recognise you*"
            )
            write(
                Fore.RED
                + "Bennet: Traveller! its so long since we\
 met! do you remember me"
            )
            write("*you tell him that you remember him*")
            write("..")
            write(
                "*after talking with 'Bennet', he tells you that \
he joined the special training in the town as you said*"
            )
            write(
                "*he finished his traing last year, then he\
 became a Traveller like you*"
            )
            write(
                Fore.BLUE
                + Style.BRIGHT
                + f"{player_Name}: I am happy that \
you became an Traveller, Bennet"
            )
            write(
                "*after you finshed talking with each other, the people\
 from the carriage thanks you for your help*"
            )
            write("*they gave 40 gold for each one you as thanks and leave*")
            print(Fore.BLUE + Style.BRIGHT + "<gold +40>")
            player_money += 40
            money()
            write(
                "*after that you said goodbye to 'Bennet' \
as everyone goes on his way*"
            )
            write(
                Fore.BLUE
                + Style.BRIGHT
                + f"{player_Name}: I\
 wish we met again, Bennet"
            )
            write(Fore.RED + "Bennet: me too , Traveller")
            write("*after that you went on your way*")
        elif bennet_job == "thief":
            write(
                "*you finish them all but someone \
appear and try to hit you!*"
            )
            write(
                "*you managed to defend yourself,\
 you try to see who is this guy*"
            )
            write(
                "*he is wearing a cloth so you cant\
 see his face clearly*"
            )
            write(Fore.RED + "??????: I am no \
here to fight I will just take my men")
            write(
                Fore.BLUE
                + Style.BRIGHT
                + f"{player_Name}: and \
I will not let you take them"
            )
            write(
                "*you started to fight each other, \
exchanging hits, after ten minutes*"
            )
            write("*both of you was tiered ffrom the fight*")
            write(
                Fore.RED
                + "??????: I shall go now,we \
might meet again, Traveller"
            )
            write(
                "*after this he disappeaars, the people from \
the carriage thanks you for your help*"
            )
            write("*they gave 40 gold to you as thanks and leave*")
            print(Fore.BLUE + Style.BRIGHT + "<gold +40>")
            player_money += 40
            money()
            write("*after that you went on your way*")
    elif fight_condition == "lose":
        player_points += random.randrange(5, 10)
        if bennet_job == "adventurer":
            write("*you are losing the fight against thier numbers!*")
            write(
                "*but some man appear , he protect you and \
finish the bandits, you helped each other*"
            )
            write("*togther both of were able to defet the bandits*")
            write(
                Fore.RED
                + "Bennet: bennet has appeared \
and no need to fear!"
            )
            write(
                "*Bennet! isnt this the name of the kid that \
tried t steal the food? 5 years have passed!*"
            )
            write(
                "*when 'Bennet' looks at you, he is surprised\
 as he instantly recognise you*"
            )
            write(
                Fore.RED
                + "Bennet: Traveller! its so long \
since we met! do you remember me"
            )
            write("*you tell him that you remember him*")
            write("..")
            write(
                "*after talking with 'Bennet', he tells you that he\
 joined the special training in the town as you said*"
            )
            write(
                "*he finished his traing last year, then he \
became a Traveller like you*"
            )
            write(
                Fore.BLUE
                + Style.BRIGHT
                + f"{player_Name}: \
I am happy that you became an Traveller, Bennet"
            )
            write(
                "*after you finshed talking with each other,\
 the people from the carriage thanks you for your help*"
            )
            write("*they gave 20 gold for each one you as thanks and leave*")
            print(Fore.BLUE + Style.BRIGHT + "<gold +20>")
            player_money += 20
            money()
            write(
                "*after that you said goodbye to 'Bennet'\
 as everyone goes on his way*"
            )
            write(
                Fore.BLUE
                + Style.BRIGHT
                + f"{player_Name}:\
 I wish we met again, Bennet"
            )
            write(Fore.RED + "Bennet: me too , Traveller")
            write("*after that you went on your way*")
        elif bennet_job == "thief":
            player_Hearts -= 1
            print(
                Fore.RED
                + f"<you lost a heart! --- \
your hearts:{player_Hearts}>"
            )
            write("*you are losing the fight against thier numbers!*")
            write("*you sufferd a lot , but you managed to eacape from them*")
            write("*after you taked your breath , you went on your way*")


# some event that is related to some items
# the black egg event (special event)
have_dragon = "no"
dragon_name = ""


def egg_event():
    global have_dragon
    global dragon_name
    global player_points
    global player_Strengh
    global player_Dexterity
    global player_Agility
    have_dragon = "yes"
    player_points += random.randrange(5, 15)
    player_Strengh += 5
    player_Dexterity += 5
    player_Agility += 5
    write(
        "*you were fighting some monsters in a forest \
and you rested after you defeted them*"
    )
    write(
        "*you open your bag to see the balck egg,\
you still wonder what it have inside it*"
    )
    write("*you take a little nap under some tree*")
    write(
        "*and while you are sleeping you hear \
some noise so you are awake*"
    )
    write(
        "*but the noise is coming from your bag, \
you open the bag to see*"
    )
    write("*its the black egg! its hatching!*")
    write(
        "*it glow for some time, then, you see \
something coming from the egg*"
    )
    write(
        "*its a baby dragon!, you found some strange\
 paper in your bag*"
    )
    write("*you pick it and start reading it*")
    write(
        "~Dear Traveller, this baby dragon will help \
during your joureny and will fight with you~"
    )
    write(
        "~and dont worry about his food he will eat \
the monsters after you kill them.  from:Lisa~"
    )
    write(
        "*you finish reading the paper and look to the\
 baby dragon sitting to you*"
    )
    write(
        "*the baby dragon is black with green eyes ,he\
 is looking to you with his big eyes*"
    )
    write("*you are thinking what his name will be*")
    dragon_name = input("your name will be:")
    write(
        Fore.BLUE
        + Style.BRIGHT
        + f"{player_Name}:\
 from now your name will be {dragon_name}"
    )
    write("*he looks happy with the name you gave to him*")
    write(f"*after that you and {dragon_name} went on your way*")


# the dungeon event8 and the mystrey map
def event8():
    global bouns_Strengh
    global bouns_Wisdom
    global bouns_Intelligence
    global total_Intelligence
    global bouns_Health
    global player_Health
    global bouns_Agility
    global weapon_stats
    global player_weapon
    global total_Agility
    global player_Hearts
    global player_Name
    global player_money
    global fight_condition
    global player_points
    global total_Health
    global total_Strengh
    global monster_health
    global monster_damege
    write(
        "*while you were walking in some forest,\
 you found an entrance for something*"
    )
    write(
        "*its a dungeon! dungeon is a place were \
you can find some ancient treasures*"
    )
    write("*but sometime its full with dangerous traps and deadly monsters*")
    write("1-enter the dungeon  2-dont enter the dungeon")
    choice = input()
    while choice not in ["1", "2"]:
        print("invalid input! try again!")
        print("1-enter the dungeon  2-dont enter the dungeon")
        choice = input()
    if choice == "1":
        player_points += random.randrange(10, 30)
        write(
            "*you think it might be rewardable \
if you entered the dungeon*"
        )
        write("*you enter the dungeon, you are walking down on the stairs*")
        write(
            "*its dark inside but there some torches on \
the walls, the stairs has ended*"
        )
        write(
            "*you are walking in a long cold hall and you\
 found 3 diffrent paths*"
        )
        write(
            "*one on the left, middle and one on the right\
 , there is also a sign*"
        )
        write("-once you walk one of the paths you cant return-")
        write(
            "-one of them will lead you to \
a treasure and the others to traps-"
        )
        write(
            "1-enter the left path  2-enter the middale path \
 3-enter the right path  4-get out from the dungeon"
        )
        choice2 = input()
        while choice2 not in ["1", "2", "3", "4"]:
            print("invalid input! try again!")
            print(
                "1-enter the left path  2-enter the middale path \
 3-enter the right path  4-get out from the dungeon"
            )
            choice2 = input()
        if choice2 == "1":
            player_points += random.randrange(8, 15)
            write("*you enter the left path*")
        elif choice2 == "2":
            player_points += random.randrange(8, 15)
            write("*you enter the middle path*")
        elif choice2 == "3":
            player_points += random.randrange(8, 15)
            write("*you enter the right path*")
        elif choice2 == "4":
            player_points += random.randrange(5, 8)
            write("*it might be dangerous inside \
,so you returned to the surface*")
            write("*after that you went on your way*")
        rate = random.randrange(3)
        if choice2 in ["1", "2", "3"]:
            # the true path
            if rate == 1:
                write(
                    "*as soon as you enter the path, the other\
 paths closed*"
                )
                write(
                    "*you still walking on the path you choosed,\
 its getting darker and darker*"
                )
                write(
                    "*finally you found yourself in a room , \
and there is a huge door infront of you*"
                )
                write("*you open the door and see a room full of gold!*")
                write("*looks like you choosed the right path!*")
                monster = random.choice(Strong_Monster)
                write(
                    f"*before you take anything from the room \
you found a {monster}!*"
                )
                write(
                    "*looks like that he is guarding the room,\
 and he dont seem to be happy*"
                )
                write("*you get ready to fight him*")
                total_Health = player_Health + bouns_Health
                total_Strengh = player_Strengh + bouns_Strengh
                monster_health = random.randrange(65, 80)
                monster_damege = random.randrange(35, 50)
                fight()
                if fight_condition == "win":
                    player_points += random.randrange(40, 70)
                    write(
                        "*you was able to defet him ,after that \
his corpse has turned to ash*"
                    )
                    write(
                        "*and before you catch your breath from \
this battle*"
                    )
                    write(
                        "*the place starts chaking, \
it will start to collapse!*"
                    )
                    write(
                        "*you tried to take as mush as you can \
from the room before it collapse*"
                    )
                    gold = random.ranadrange(10, 200)
                    write(Fore.BLUE + Style.BRIGHT + f"<gold +{gold}!>")
                    write(
                        "*after running for 15 minutes, you manage to \
escape from the collapsing dungeon*"
                    )
                    write("*after that you went on your way*")
                elif fight_condition == "lose":
                    player_points += random.randrange(10, 20)
                    player_Hearts -= 1
                    write(
                        Fore.RED
                        + f"<you lost a heart!>\
<your hearts:{player_Hearts}>"
                    )
                    write(
                        "*looks like your not strong \
enough to defet him*"
                    )
                    write(
                        "*he gives you a strong hit that \
sent you out off the room*"
                    )
                    write(
                        "*he tries to get you, but looks like \
that he cant leave the room*"
                    )
                    write(
                        "*you went out of the dungeon \
as you sufferd a lot*"
                    )
                    write("*after you went on your way*")
            else:
                write(
                    "*after you enter the path you\
 face some arrows traps*"
                )
                write("*you manage to avoid them, but suddenly*")
                write("*a huge stone ball started rolling towards you!*")
                write("*you start running for your life!*")
                total_Agility = player_Agility + bouns_Agility
                rate = 75 + total_Agility
                succes = random.randrange(100)
                if succes <= rate:
                    player_points += random.randrange(10, 20)
                    write("*you manage to run from huge stone ball!*")
                else:
                    write(
                        "you didnt manage to run from\
the ball and it crush you"
                    )
                    player_Hearts -= 1
                    write(
                        Fore.RED
                        + f"<you lost a heart!> \
<your hearts:{player_Hearts}>"
                    )
                    write("*but somehow you manage to survive from it*")
                write("*after you rested from the ball chase*")
                write("*looks like that you choosed the wrong path!*")
                write(
                    "*you rest for a while, you rest to the \
wall, some mechanisim activated!*"
                )
                write(
                    "*you manage to find some secret room!, it seems\
 that it lead to a labyrinth*"
                )
                write("1-enter the labyrinth  2-get out off the dungeon")
                choice3 = input()
                while choice3 not in ["1", "2"]:
                    print("invalid input! try again!")
                    print("1-enter the labyrinth  2-get out off the dungeon")
                    choice3 = input()
                if choice3 == "1":
                    write(
                        "*you think that you might find \
some hidden treasure*"
                    )
                    write("*you start exploring the labyrinth*")
                    if "mysrtious map" in player_inventory:
                        player_points += random.randrange(15, 20)
                        write(
                            "*you remember the mysrtious\
 map you bought from the maps guy*"
                        )
                        write("*you take the map from your bag*")
                        write(
                            "*you start inspecting the map, it looks \
like that its the labyrinth's map*"
                        )
                        write("*you started following \
the map until you find a room*")
                        write(
                            "*there is one single weapon in the middle \
of the room and there is an exit stairs*"
                        )
                        rate = random.randrange(3)
                        that_weapon = ""
                        beta_strengh = 0
                        beta_agility = 0
                        beta_dexterity = 0
                        beta_wisdom = 0
                        beta_intelligence = 0
                        beta_health = 0
                        if rate == 1:
                            that_weapon = "Aatrox blade"
                            that_stats = "str +30  agi +10  dex +10"
                            beta_strengh = 30
                            beta_agility = 10
                            beta_dexterity = 10
                        elif rate == 2:
                            that_weapon = "Raahst scythe"
                            that_stats = "str +10  agi +30  dex +10"
                            beta_strengh = 10
                            beta_agility = 30
                            beta_dexterity = 10
                        else:
                            that_weapon = "Naafiri daggers"
                            that_stats = "str +10  agi +10  dex +30"
                            beta_strengh = 10
                            beta_agility = 10
                            beta_dexterity = 30
                        write(
                            "*there is a paper near the weapon\
, you read the paper*"
                        )
                        write(
                            f"-here lays {that_weapon}\
the demonic weapon-"
                        )
                        write(
                            "-even the strongest men couldnt \
bear the power of this weapon-"
                        )
                        write(
                            "-its said there is a demon\
sealed inside this weapon-"
                        )
                        write(
                            "-if this demon managed to control \
the holder it might bring a new disaster-"
                        )
                        write(
                            "*you finished reading the paper\
and now your looking at the weapon*"
                        )
                        write("1-take the weapon")
                        write(
                            f"the weapon:{that_weapon}\
--- stats:{that_stats}"
                        )
                        write(
                            f"your weapon:{player_weapon}\
 --- stats:{weapon_stats}"
                        )
                        write("2-leave it")
                        choice4 = input()
                        while choice4 not in ["1", "2"]:
                            print("invalid input! try again!")
                            print(
                                f"the weapon:{that_weapon}\
--- stats:{that_stats}"
                            )
                            print(
                                f"your weapon:{player_weapon}\
 --- stats:{weapon_stats}"
                            )
                            print("2-leave it")
                            choice4 = input()
                        if choice4 == "1":
                            player_points += random.randrange(5, 25)
                            player_weapon = that_weapon
                            weapon_stats = that_stats
                            bouns_Health = beta_health
                            bouns_Strengh = beta_strengh
                            bouns_Agility = beta_agility
                            bouns_Intelligence = beta_intelligence
                            bouns_Dexterity = beta_dexterity
                            bouns_Wisdom = beta_wisdom
                            write(
                                Fore.MAGENTA
                                + f"<+{that_weapon}>\
  <{that_stats}>"
                            )
                            write("*you took the weapon!*")
                            write("*as soon as you took the weapon*")
                            write(
                                "*you started to feel strange headache,\
 you start hearing sounds*"
                            )
                            write(Fore.RED + "FREE US , FREE US")
                            write(
                                "*you try to calm yourself\
 and controlling yourself*"
                            )
                            chance = [1, 2, 3, 4, 5]
                            rate = random.choice(chance)
                            if rate in [1, 2, 3, 4]:
                                write(
                                    "*you managed to \
control the weapon's power*"
                                )
                                write("*you taked the exit stairs*")
                                write(
                                    "*you rest for while,\
 then you on your way*"
                                )
                            else:
                                write(
                                    "*you didnt manage to\
 control the weapon's power*"
                                )
                                write(
                                    "*it's power is overwhelming,\
 they are stronger than you*"
                                )
                                write(
                                    "*they manage to control\
 your body now they are free*"
                                )
                                write("*by the time , your soul is fading*")
                                write(
                                    "*you lost both of \
your body and your soul*"
                                )
                                write("*you died*")
                                player_Hearts = 0
                        elif choice4 == "2":
                            player_points += random.randrange(10, 20)
                            write(
                                "*you dont like the idea\
 of this cursed weapon*"
                            )
                            write(
                                "*you lest the weapon \
and take the exit stairs*"
                            )
                            write("*after that you went on your way*")
                    else:
                        write(
                            "*sadly you cant find your way in\
 this labyrinth as you dont have a map*"
                        )
                        write(
                            "*you try to leave the labyrinth \
as its a waste of time*"
                        )
                        total_Intelligence =\
                         player_Intelligence + bouns_Intelligence
                        total_Wisdom = player_Wisdom + bouns_Wisdom
                        rate = 50 + total_Intelligence + total_Wisdom
                        succes = random.randrange(100)
                        if succes <= rate:
                            write("*you were able to find\
 the way you came from*")
                            write("*you exit from the dungeon*")
                            write("*after that, you went on your way*")
                        else:
                            player_Hearts -= 1
                            write("*you didnt find the way you came from!*")
                            write(
                                "*you try for so long \
to find an exit but you couldint*"
                            )
                            write(
                                "*you dont know for\
 how long you have been here*"
                            )
                            write(
                                "*you start feel hungry \
, you are losing your strengh*"
                            )
                            write(
                                Fore.RED
                                + f"<you lost a heart!>\
  <your hearts:{player_Hearts}>"
                            )
                            write(
                                "*your water has ended, \
and before you lose hope*"
                            )
                            write("*you manage to find an exit!*")
                            write(
                                "*you manage to \
escape from this entire dungeon*"
                            )
                            write(
                                "*after you\
 rested for a while, you went on your way*"
                            )
                elif choice3 == "2":
                    player_points += random.randrange(3, 8)
                    write("*you think it might be a lot\
 dangerous than before*")
                    write("*you turn around and get out from the dungeon*")
                    write("*after that you went on your way*")
    elif choice == "2":
        player_points += random.randrange(5, 15)
        write("*it might be dangerous inside ,so you ignored it*")
        write("*after that you went on your way*")


# the final boss final battle in the game 
# --- this game taked so much time to finish
third_town = random.choice(visited_towns)
visited_towns.remove(third_town)
last_town = random.choice(visited_towns)


def disaster():
    global player_Intelligence
    global player_Wisdom
    global player_Dexterity
    global player_Agility
    global player_Strengh
    global player_Health
    global player_money
    global player_points
    global player_Hearts
    write(f"*after some time of walking you started to see {third_town}*")
    write(
        "*you arrive to entrance, looks like they dont take\
 fees to enter the town*"
    )
    write("*you looked for some quiet place*")
    write("*you rested from the long joureny*")
    write(
        "*the dream of guy and the destroyed\
 place, it comes again and again*"
    )
    write(
        "*however, you decided to train yourself before the \
disaster come*"
    )
    write("*you will train for about 3 months*")
    write("*you rented a place you can train in freely*")
    write("*you started your training*")
    player_Intelligence += 5
    player_Wisdom += 5
    player_Dexterity += 5
    player_Agility += 5
    player_Strengh += 5
    player_Health += 15
    cooldown()
    show_stats()
    write("~after two months~")
    write("*you wake up some day to the sound of knocking the door*")
    write(f"mail man:is {player_Name} there? there is a message for you")
    write("*you open the door and take the message from him*")
    write("*you started reading the message*")
    write(Style.BRIGHT + "~hello {player_Name}, i hope you are in your best~")
    write(
        Style.BRIGHT
        + "~we wanted to inform you that we discoverd\
 that the disaster is {the_disaster}~"
    )
    write(Style.BRIGHT + "~we think he is going to attack {last_town}~")
    write(
        Style.BRIGHT
        + "~we dont know when but we think it \
might be after three weeks~"
    )
    write(
        Style.BRIGHT
        + "~if you intend to fight it please inform \
us so we can make sure that we can kill him~"
    )
    write(Style.BRIGHT + "~from: Varka~")
    write("*you finsished reading the meesage*")
    write("1-team with the knights  2-attack him by yourself")
    choice = input()
    # choosing how do you want to fight the final boss
    while choice not in ["1", "2"]:
        print("invalid input! try again!")
        print("1-team with the knights  2-fight him by yourself")
        choice = input()
    if choice == "1":
        player_points += random.randrange(70, 100)
        player_Agility += 30
        player_Strengh += 30
        player_Dexterity += 30
        player_Health += 40
        write("you decide that you will fight with the knights")
        write("you send them a message to let them know")
        write("you prepare yourself before going to the knights")
        write(
            "you train for a week and then you go, \
but before you go to the knights"
        )
        write(f"you take 3 days to arrive to {last_town}")
        write("but when you arrived,you was comletely shocked")
        write(
            "the destroyed place from your dream ,\
it was warning from the disaster"
        )
        write("you ask some people who still alive about what happend here")
        write(
            "they tell you that the disaster attacked \
the town before six days from now"
        )
        write(f"they also tell you that the disaster is going to {sec_town}")
        write(
            "its where the knights of favonius\
 and the orphanage are!"
        )
        write(
            "you thanks them for the information \
,gave them resources to help them"
        )
        write(
            f"you went to {sec_town} as fast as \
you can, and you arrive after two days"
        )
        write("you went to the headquarters of the knights!")
        write("you tell them about the disaster")
        write(
            f"you started making a plan to make\
 sure you will defet the {the_disaster}"
        )
        write(
            f"you and the knights managed to \
set a trap for the {the_disaster}"
        )
        write(f"after two days, the {the_disaster} was near the town")
        write("you started the plan")
        rate = [1, 2]
        succes = random.choice(rate)
        if succes == 1:
            write(f"you manage to pull the {the_disaster} to your trap")
            write(
                f"all of you started fighting with the {the_disaster}\
 as he falls in the trap"
            )
            monster_health = random.randrange(100, 150)
            monster_damege = random.randrange(70, 90)
            show_stats()
            print(
                f"the {the_disaster} stats hp:{monster_health}\
 strengh:{monster_damege}"
            )
        else:
            write(f"you didnt manage to pull the {the_disaster} to your trap")
            write("he looks furious and start attacking you all")
            write(f"all of you started fighting with the {the_disaster}")
            monster_health = random.randrange(200, 250)
            monster_damege = random.randrange(100, 140)
            show_stats()
            print(
                f"the {the_disaster} stats hp:{monster_health}\
 strengh:{monster_damege}"
            )
        fight()
        if fight_condition == "win":
            player_points += random.randrange(100, 200)
            write("all of you fought deadly")
            write("as the destiny of the town depends on you")
            write("...")
            write(f"finally you managed to kill the {the_disaster}!")
            write("but sadly , 10 knights has died in this battle")
            write("and Varka... was one of them")
            write(
                "but at least you and the other knights managed \
to protect this humanity from this disaster"
            )
            write("and the world has lived in peace")
            write("and you was story was known on all the world")
            write("and you was known as")
            write(
                Fore.BLUE
                + Back.WHITE
                + f"{player_Name}, \
the {the_disaster} slayer"
            )
        else:
            player_points += random.randrange(50, 70)
            write("all of you fought deadly")
            write("as the destiny of the town depends on you")
            write("...")
            write(
                f"unluckly, you wernt strong enough\
 to kill the {the_disaster}!"
            )
            write("many has died during this fight")
            write("you decided that this will be your last fight")
            write(
                "you managed to deal a huge damage to him \
but your life was the cost"
            )
            write("this gave the remain knights a chance to kill him")
            write(
                "Jean and Varka managed to kill him, but \
Varka lost his left arm"
            )
            write("you died but at least the world will live in peace")
            player_Hearts = 0
    else:
        player_points += random.randrange(50, 150)
        write("you decided that you fight him by yourself")
        write("just before you go to the town to fight the disaster")
        write("you went to some shop to buy something that might helps you")
        write("while walking past the shop")
        write("suddenly, you was teleported to a strange space")
        write("the place is like standing in the night with to many stars")
        print("")
        write(
            Fore.BLUE
            + Style.BRIGHT
            + " 'D#a!@$a%': I think I made \
you wait for so long"
        )
        print("")
        write(
            "someone appaer in front of you, he is tall , with pale skin \
and light yellow hair, and his eyes had a star symbol"
        )
        write(
            "its the man from the dream! you try\
 to say something but you cant"
        )
        write("looks like there is a force of some kind in this place")
        print("")
        write(
            Fore.BLUE
            + Style.BRIGHT
            + " 'D#a!@$a%': oh, can you gave me the crystal? "
        )
        print("")
        write(
            "you gave him the crystall, looks like he was the one\
 that gave you the cryatal"
        )
        write(
            "as you gave him the crystal, he started modifying it, \
minutes and he finished"
        )
        print("")
        write(
            Fore.BLUE
            + Style.BRIGHT
            + " 'D#a!@$a%': take, it should be working now "
        )
        print("")
        write("as soon as you take the crystal it enters your body")
        write("you started feeling stronger")
        player_Agility += 40
        player_Strengh += 40
        player_Dexterity += 40
        player_Health += 45
        print("")
        write(
            Fore.BLUE
            + Style.BRIGHT
            + " 'D#a!@$a%': well, I think i have done my job,\
 time to say goodbye, and try not to waste time "
        )
        print("")
        write(
            "Wait! you still dont know his name, you tried to ask\
 him abiut his name, but you return to the town"
        )
        write(f"after that you went on your way to {last_town}")
        cooldown()
        write("you arrive there after three days, the place is quite peaceful")
        write("you walked a little bit in the town")
        if bennet_job == "adventurer":
            player_Agility += 10
            player_Strengh += 10
            player_Dexterity += 10
            player_Health += 15
            write("while walking in the town's streets you find 'Bennet'")
            write(Fore.RED + "Bennet: hey Traveller! long time no see!")
            write("after talking with bennet for some time")
            write(
                "he tells you that he came here\
 after exploring the nearby area"
            )
            write(
                f"you tell him about the {the_disaster}\
 ,that will come here"
            )
            write(
                "he tells you that he will not surrender and\
 will fight to the last breath"
            )
            write(
                Fore.RED
                + "Bennet: Traveller, why your face still looks\
 the same as from 5 years?"
            )
            write("you tell him the whole story , and he looks very amazed")
            write("after talking for some time you left each other")
        write("after some time the night has began")
        write("you went to some inn to sleep this night")
        write("...")
        write("you wake in the next day to sounds of shouting and screaming!")
        write("you left the inn to see what is happening")
        write("you discover that the {the_disaster} is near the town!")
        write(
            "you tried to find anyone to fight with \
you but you found nobody"
        )
        if bennet_job == "adventurer":
            write("it was only Bennet who will fights with you")
        write(
            "you went outside the town to see the {the_disaster}\
 coming to the town"
        )
        write("you sharpened your weapon and ready to fight him")
        monster_health = random.randrange(200, 250)
        monster_damege = random.randrange(100, 140)
        show_stats()
        print(
            f"the {the_disaster} stats hp:{monster_health}\
 strengh:{monster_damege}"
        )
        fight()
        if fight_condition == "win":
            player_points += random.randrange(150, 300)
            write(" you fought deadly")
            write("as the destiny of towns depends on you")
            write("...")
            write(f"finally you managed to kill the {the_disaster}!")
            write("you managed to protect this humanity from this disaster")
            write("and the world has lived in peace")
            write("and your story was known on all the world")
            write("and you was known as")
            write(
                Fore.BLUE
                + Back.WHITE
                + f"{player_Name},\
 the {the_disaster} slayer"
            )
        else:
            player_points -= random.randrange(50, 100)
            write(" you fought deadly")
            write("as the destiny of towns depends on you")
            write("...")
            write(
                f"but you wasn't strong enought to defet\
 the {the_disaster}!"
            )
            write("you take so mush damage from this fight")
            write(
                f"you see the {the_disaster} destroying \
the town infront of you!"
            )
            write("you couldint save the town!")
            write(
                "you are bleeding so much ,at the end you\
 died from your injuries!"
            )
            player_Hearts = 0


# here i call the funcations i made
def main_game_func():
    global player_Hearts
    while True:
        game_intro()
        first_events = [event1, event2, event3, event4, event5, event6]
        intro_game()
        character_info()
        Before_leaving()
        show_stats()
        print(f"your score is {player_points} ")
        cooldown()
        for i in range(4):
            random_event = random.choice(first_events)
            random_event()
            first_events.remove(random_event)
            # this if loop to make sure that the player have enought hearts
            if player_Hearts <= 0:
                break
            show_stats()
            print(f"your score is {player_points} ")
            cooldown()
        second_town()
        print(f"your score is {player_points} ")
        if player_Hearts <= 0:
            break
        show_stats()
        cooldown()
        if "Black Egg" in player_inventory:
            egg_event()
            player_inventory.remove("Black Egg")
        first_events.append(event7)
        first_events.append(event8)
        for i in range(4):
            random_event = random.choice(first_events)
            random_event()
            first_events.remove(random_event)
            if player_Hearts <= 0:
                break
            show_stats()
            print(f"your score is {player_points} ")
            cooldown()
            if player_Hearts <= 0:
                break
        disaster()
        if player_Hearts <= 0:
            break
        break
    if player_Hearts > 0:
        print(Style.BRIGHT + "You won!  <congratulation>")
    else:
        print(Style.BRIGHT + "You lost!  <game over>")
    print(f"your final score is {player_points} ")


# asking the player if he wants to play again , and run the game
def game():
    while True:
        main_game_func()
        write("Thanks for playing our game!")
        write("want to play again?")
        choice = input("enter 'yes/no' :")
        while choice not in ["yes", "no"]:
            print("invalid input! try again!")
            choice = input("enter 'yes/no' :")
        if choice == "yes":
            pass
        elif choice == "no":
            break


game()
# running the whole game
