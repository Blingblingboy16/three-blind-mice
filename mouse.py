import random
import time
import shutil

# === ASCII Arts ===

hard_mouse_art = r"""
      /\           /\
     ( \\_________// )
      \_\  o_ _o  /_/
        ( ===V=== )
        /  '-^-'  \ Hard
 ------""---------""--------
|                          |
|                          |
|                          |
|                          |
|                          |
 ---------------------------
------------------------------------------------
"""

hearing_mouse_art = r"""
             (\-.
             / _`> .---------.
     _)     / _)=  |'-------'|
    (      / _/    |O   O   o|
jgs  `-.__(___)_   | o O . o |
                   `---------'
------------------------------------------------
"""

telepathy_mouse_art = r"""
             (\-.
             / _`> .---------.
     _)     / _)=  |'-------'|
    (      / _/    |O   O   o|
jgs  `-.__(___)_   | o O . o |
                   `---------'
------------------------------------------------
"""

great_oak_tree_art = r"""
               &&& &&  & &&
           && &\/&\|& ()|/ @, &&
           &\/(/&/&||/& /_/)_&/_&
        &() &\/&|()|/&\/ '%" & ()
       &_\_&&_\ |& |&&/&__%_/_& &&
     &&   && & &| &| /& & % ()& /&&
      ()&_---()&\&\|&&-&&--%---()~
          &&     \|||
                  |||
                  |||
                  |||
            , -=-~  .-^- _
"""

wizard_art = r"""
                            /\
                            /  \
                           |    |
                         --:'''':--
                           :'_' :
                           _:"":\___
            ' '      ____.' :::     '._
           . *=====<<=)           \    :
            .  '      '-'-'\_      /'._.'
                             \====:_ ""
                            .'     \\
                           :       :
                          /   :    \
                         :   .      '.
         ,. _        snd :  : :      :
      '-'    ).          :__:-:__.;--'
    (        '  )        '-'   '-'
 ( -   .00.   - _
(    .'  _ )     )
'-  ()_.\,\,   -
"""

cow_art = r"""
             /)  (\
        .-._((,~~.))_.-,
         `=.   99   ,='
           / ,o~~o. \
          { { .__. } }
           ) `~~~\' (
          /`-._  _\.-\
         /         )  \
       ,-X        #   X-.
hjw   /   \          /   \
     (     )| |  | |(     )
      \   / | |  | | \   /
       \_(.-( )--( )-.)_/
       /_,\ ) /  \ ( /._\
           /_,\  /._\
"""

# List of mouse ASCII arts for cycling display after adventures
mice_arts = [hard_mouse_art, hearing_mouse_art, telepathy_mouse_art]

# Global index to track which mouse ASCII to show next
last_mouse_art_index = -1  


# === Utility Functions ===

def press_enter_to_continue():
    """Prompt player to press Enter to continue."""
    input("\nPress Enter to continue...")

def print_centered_art_with_pause(art):
    """
    Print ASCII art centered on the screen.
    Then pause and wait for player to press Enter.
    """
    width = shutil.get_terminal_size((80, 20)).columns
    for line in art.splitlines():
        print(line.center(width))
    press_enter_to_continue()

def print_centered_art_with_delay(art, delay=1.5):
    """
    Print ASCII art centered on the screen.
    Pause for 'delay' seconds without requiring player input.
    """
    width = shutil.get_terminal_size((80, 20)).columns
    for line in art.splitlines():
        print(line.center(width))
    time.sleep(delay)

def slow_print(text, delay=1.0):
    """
    Print text to console and pause for a moment.
    Useful to avoid text appearing too quickly.
    """
    print(text)
    time.sleep(delay)


# === Game Classes and Logic ===

class Mouse:
    """
    Represents the player mouse with all stats and inventory.
    """
    def __init__(self, name, trait):
        self.name = name                # Mouse's name (Mouse 1, 2, or 3)
        self.trait = trait              # Special trait (Super Strong, Hearing, Telepathy)
        self.health = 10.0              # Current health points
        self.hunger = 5.0               # Current hunger level
        self.trinkets = 0               # Count of collected trinkets
        self.adventure = 0              # Adventure points collected
        self.backpack = []              # List of items currently carried
        self.max_backpack_size = 4      # Maximum capacity of backpack
        self.rations = 0                # Amount of rations in inventory
        self.seeds = 0                  # Amount of seeds (snacks) in inventory

    def add_item(self, item):
        """
        Add an item to backpack if there is space.
        Otherwise notify player backpack is full.
        """
        if len(self.backpack) < self.max_backpack_size:
            self.backpack.append(item)
            slow_print(f"Added {item} to backpack.", 0.7)
        else:
            slow_print(f"Backpack is full! Could not add: {item}", 0.7)

    def has_item(self, item_name):
        """Check if the backpack contains a specific item."""
        return item_name in self.backpack

    def remove_item(self, item_name):
        """
        Remove an item from the backpack if present.
        Returns True if removed, False otherwise.
        """
        if item_name in self.backpack:
            self.backpack.remove(item_name)
            return True
        return False

    def display_stats(self):
        """Print the current stats and inventory of the mouse."""
        print(f"\n--- {self.name} Stats ---")
        print(f"Trait: {self.trait}")
        print(f"Health: {self.health:.1f}")
        print(f"Hunger: {self.hunger:.1f}")
        print(f"Trinkets: {self.trinkets}")
        print(f"Adventure Points: {self.adventure}")
        print(f"Backpack: {', '.join(self.backpack) if self.backpack else 'Empty'}")
        print(f"Rations: {self.rations}")
        print(f"Seeds: {self.seeds}")
        print("-----------------------")


# === Player Setup Functions ===

def choose_mouse():
    """
    Prompt the player to choose a mouse character.
    Displays names, traits, and shows ASCII art of chosen mouse.
    Returns a Mouse object.
    """
    mice = [
        ("Mouse 1", "Super Strong", hard_mouse_art),
        ("Mouse 2", "Super Hearing", hearing_mouse_art),
        ("Mouse 3", "Telepathy", telepathy_mouse_art)
    ]

    slow_print("Choose your mouse:\n", 1)
    for idx, (name, trait, art) in enumerate(mice, start=1):
        slow_print(f"{idx}. {name} - {trait}", 0.5)

    choice = 0
    while choice not in [1, 2, 3]:
        try:
            choice = int(input("Enter 1, 2, or 3: "))
        except ValueError:
            continue

    selected = mice[choice - 1]
    slow_print(f"\nYou chose {selected[0]} - {selected[1]}!\n", 1)
    print_centered_art_with_delay(selected[2], delay=1.5)

    return Mouse(selected[0], selected[1])


def choose_starting_items(mouse):
    """
    Let player pick 2 starting items for the backpack.
    Also sets initial rations count if chosen.
    """
    items = ["Torch", "Sleeping Bag", "Rations (3 days)", "Temporary Vision"]
    chosen = []

    slow_print("\nChoose 2 starting items for your backpack:", 1)
    for idx, item in enumerate(items, start=1):
        slow_print(f"{idx}. {item}", 0.5)

    while len(chosen) < 2:
        try:
            choice = int(input(f"Select item {len(chosen)+1}: "))
            if choice < 1 or choice > len(items):
                slow_print("Invalid choice. Try again.", 0.5)
            elif items[choice - 1] in chosen:
                slow_print("You already chose that item. Pick another.", 0.5)
            else:
                chosen.append(items[choice - 1])
        except ValueError:
            slow_print("Invalid input. Enter a number.", 0.5)

    for item in chosen:
        mouse.add_item(item)
        # Add rations count if rations were chosen
        if item.startswith("Rations"):
            days = int(item.split("(")[1].split()[0])
            mouse.rations += days


# === Story Introduction ===

def start_story_intro():
    """
    Print the introductory story that sets the scene at the Great Oak Tree.
    """
    intro = """
You stand beneath the Great Oak Tree, the towering sentinel of your homeland.
A gentle breeze rustles the leaves as you notice a small scroll lying at the base of the trunk.
You unroll the scroll and read:

'Brave mouse, your adventure begins. Journey through the fields and forests, gather treasures, and survive the dangers ahead.
Seek out the wizard and the wise cow, for they hold secrets that will aid you.
Good luck.'

Your quest awaits.
"""
    slow_print(intro, delay=2)


# === Encounters ===

def encounter_hawk(mouse):
    """
    Hawk encounter scenario.
    Different outcomes depending on mouse trait and items in backpack.
    Possible health loss if unsuccessful.
    """
    slow_print("\nEncounter: The Hawk", 1)
    if mouse.trait == "Super Hearing":
        slow_print("Thanks to your super hearing, you detect the hawk early and escape, finding a seed on your route!", 1)
        mouse.seeds += 1
    else:
        slow_print("You hear the hawk circling closer...", 1)
        if mouse.has_item("Torch"):
            choice = input("Wave your torch to scare the hawk away? (y/n): ").strip().lower()
            if choice == "y":
                slow_print("You wave your torch and the hawk flies away! You find a seed nearby.", 1)
                mouse.seeds += 1
                mouse.remove_item("Torch")  # Torch used up
                return
        if mouse.rations > 0:
            choice = input("Offer a ration as peace offering? (y/n): ").strip().lower()
            if choice == "y":
                mouse.rations -= 1
                slow_print("You offer a ration, and the hawk flies away.", 1)
                return
        slow_print("You are attacked by the hawk and lose 2 health points.", 1)
        mouse.health -= 2


def encounter_mouse_trap(mouse):
    """
    Mouse trap encounter.
    Can escape with Temporary Vision or Strength,
    otherwise rescued by wizard with trade options.
    """
    slow_print("\nEncounter: The Mouse Trap", 1)
    if mouse.has_item("Temporary Vision"):
        slow_print("Your temporary vision helps you see and avoid the trap.", 1)
        mouse.remove_item("Temporary Vision")  # Remove one-time use item
    else:
        slow_print("You fall into a mouse trap!", 1)
        if mouse.trait == "Super Strong":
            slow_print("Using your strength, you pry open the trap and escape with minor injury (-0.5 health).", 1)
            mouse.health -= 0.5
        else:
            slow_print("You must wait for help. A wizard appears and frees you.", 1)
            # Show wizard ASCII art with pause
            print_centered_art_with_pause(wizard_art)

            if mouse.trait == "Telepathy":
                if mouse.rations > 0:
                    choice = input("Trade a ration for a healing potion? (y/n): ").strip().lower()
                    if choice == "y":
                        mouse.rations -= 1
                        mouse.health = 10.0
                        slow_print("You trade a ration for a healing potion and restore your health to full!", 1)
                    else:
                        slow_print("You decline and suffer -3 health.", 1)
                        mouse.health -= 3
                else:
                    slow_print("No rations to trade. You suffer -3 health.", 1)
                    mouse.health -= 3
            elif mouse.trait == "Super Hearing":
                slow_print("You suffer -3 health and cannot communicate with the wizard.", 1)
                mouse.health -= 3
            else:
                slow_print("You have no way to communicate and suffer -3 health.", 1)
                mouse.health -= 3


def encounter_cold_night(mouse):
    """
    Cold and windy night scenario.
    Different outcomes depending on torch or sleeping bag.
    Choices can affect health and ration use.
    """
    slow_print("\nEncounter: Cold and Windy Night", 1)
    if mouse.has_item("Torch"):
        slow_print("You light a fire easily with your torch and stay warm all night.", 1)
    elif mouse.has_item("Sleeping Bag"):
        slow_print("You survive the cold night with some frostbite (-1 health).", 1)
        mouse.health -= 1
    else:
        slow_print("You must build a shelter, taking energy and food.", 1)
        if mouse.rations > 0:
            choice = input("Use 1 ration to build a shelter and reduce damage? (y/n): ").strip().lower()
            if choice == "y":
                mouse.rations -= 1
                slow_print("You build a shelter and take only -1 health damage.", 1)
                mouse.health -= 1
            else:
                slow_print("You take full damage (-3 health).", 1)
                mouse.health -= 3
        else:
            slow_print("No rations left. You take full damage (-3 health).", 1)
            mouse.health -= 3


def encounter_cow_trade(mouse):
    """
    Encounter with the cow who offers a trade.
    Gives player a crystal and seeds.
    Shows cow ASCII art with pause.
    """
    slow_print("\nEncounter: The Cow", 1)
    slow_print('The cow greets you warmly and offers a trade for your listening ear.', 1)
    print_centered_art_with_pause(cow_art)  # Cow ASCII with pause
    slow_print("You gain a crystal and two seeds.", 1)
    mouse.trinkets += 1
    mouse.seeds += 2
    mouse.adventure += 1


def random_find(mouse):
    """
    Random find event.
    Player can find cheese, seeds, rations, trinkets, or scrolls.
    Each affects player stats or inventory.
    """
    finds = ["cheese", "seeds", "rations", "trinket", "scroll"]
    find = random.choice(finds)
    slow_print(f"\nYou find some {find}!", 1)
    if find == "cheese":
        slow_print("You eat the cheese and restore 1 hunger.", 1)
        mouse.hunger += 1
    elif find == "seeds":
        slow_print("You stash the seeds for later (+2 hunger when eaten).", 1)
        mouse.seeds += 2
    elif find == "rations":
        slow_print("You add rations to your backpack (+3 hunger when eaten).", 1)
        mouse.rations += 3
    elif find == "trinket":
        slow_print("A shiny trinket! Your collection grows.", 1)
        mouse.trinkets += 1
    elif find == "scroll":
        slow_print("A mysterious scroll! Your adventure points increase.", 1)
        mouse.adventure += 2


def perform_encounter(mouse):
    """
    Randomly select and perform one of the available encounters.
    Adds variety to the adventure.
    """
    encounters = [
        encounter_hawk,
        encounter_mouse_trap,
        encounter_cold_night,
        encounter_cow_trade,
        random_find
    ]
    encounter = random.choice(encounters)
    encounter(mouse)
    time.sleep(1.5)  # short delay after encounter


# === Daily Updates and Display ===

def update_stats_each_day(mouse):
    """
    At the end of each day:
    - Reduce hunger by 1
    - If hunger is negative, reduce health by 0.5 (starvation)
    """
    mouse.hunger -= 1
    if mouse.hunger < 0:
        health_loss = 0.5
        slow_print(f"Hunger is negative! You lose {health_loss} health due to starvation.", 1)
        mouse.health -= health_loss


def print_day_banner(day):
    """
    Print a simple centered banner for the current day.
    """
    banner = f"""
=========================
        Day {day}
=========================
"""
    print_centered_art_with_delay(banner, delay=1.5)


def display_next_mouse_art():
    """
    Cycle through the mice ASCII arts to show a different mouse each day.
    Prints with a brief delay.
    """
    global last_mouse_art_index
    last_mouse_art_index = (last_mouse_art_index + 1) % len(mice_arts)
    print_centered_art_with_delay(mice_arts[last_mouse_art_index], delay=1.5)


def eat_food(mouse):
    """
    Allow player to eat seeds or rations to restore hunger.
    Seeds add +2 hunger, rations +3 hunger.
    One unit of food is removed when eaten.
    """
    available_food = []
    if mouse.seeds > 0:
        available_food.append("Seeds")
    if mouse.rations > 0:
        available_food.append("Rations")

    if not available_food:
        slow_print("You have no food to eat.", 1)
        return

    slow_print("\nYour hunger is low. You should eat something.", 1)
    slow_print("You have:", 0.5)
    for idx, food in enumerate(available_food, 1):
        slow_print(f"{idx}. {food}", 0.5)

    choice = 0
    while choice not in range(1, len(available_food) + 1):
        try:
            choice = int(input(f"Choose food to eat (1-{len(available_food)}): "))
        except ValueError:
            continue

    food_chosen = available_food[choice - 1]
    if food_chosen == "Seeds":
        mouse.seeds -= 1
        mouse.hunger += 2
        slow_print("You eat some seeds and feel a bit better (+2 hunger).", 1)
    else:
        mouse.rations -= 1
        mouse.hunger += 3
        slow_print("You eat some rations and feel more nourished (+3 hunger).", 1)


# === Main Game Loop ===

def main():
    """
    Main function to run the game.
    Handles game loop, daily updates, encounters, and user input.
    """
    slow_print("Welcome to Three Blind Mice Adventure!\n", 1)

    # Player chooses mouse and starting items
    mouse = choose_mouse()
    choose_starting_items(mouse)

    # Show Great Oak Tree at game start with pause
    print_centered_art_with_pause(great_oak_tree_art)
    start_story_intro()

    day = 1
    playing = True

    while playing:
        print_day_banner(day)

        # Display current mouse art for flavor
        display_next_mouse_art()

        mouse.display_stats()

        # Perform a random encounter for the day
        perform_encounter(mouse)

        # Daily stat updates: hunger reduces, starvation damages health
        update_stats_each_day(mouse)

        # Warn player if hunger is low, offer to eat
        if mouse.hunger < 2:
            slow_print("\nWarning: Your hunger is very low!", 1)
            eat_prompt = input("Would you like to eat now? (y/n): ").strip().lower()
            if eat_prompt == "y":
                eat_food(mouse)

        # Check if player has died
        if mouse.health <= 0:
            slow_print("\nYour health has dropped to zero or below. You have perished on your adventure.", 2)
            choice = input("Play again? (y/n): ").strip().lower()
            if choice == "y":
                mouse = choose_mouse()
                choose_starting_items(mouse)
                day = 1
                last_mouse_art_index = -1
                print_centered_art_with_pause(great_oak_tree_art)
                start_story_intro()
                continue
            else:
                slow_print("Thanks for playing!", 1)
                break

        # Ask player to continue or quit game
        action = input("\nPress Enter to go to next day or type 'quit' to exit: ").strip().lower()
        if action == "quit":
            slow_print("Thanks for playing!", 1)
            playing = False
        else:
            mouse.adventure += 1
            day += 1


if __name__ == "__main__":
    main()