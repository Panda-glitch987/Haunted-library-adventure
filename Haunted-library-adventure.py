# Haunted Library - Choose Your Own Adventure
# Save as haunted_library.py and run with: python3 haunted_library.py
#
# This script is organized into functions representing rooms/scenes.
# Each function handles choices for that scene and calls other scene functions.
# The get_choice helper reads input() and validates the player's choice.
#
# There are at least 3 levels of choices and 4 possible endings.

import sys


def get_choice(prompt, options):
    """
    Prompt the player and return a normalized option from 'options'.
    options: list of acceptable lowercase choice keywords (e.g., ['left', 'right'])
    The function keeps asking until a valid option is given.
    """
    options_display = "/".join(options)
    while True:
        choice = input(f"{prompt} ({options_display}): ").strip().lower()
        # allow single-letter shortcuts if they match first letters
        for opt in options:
            if choice == opt or (len(choice) == 1 and choice == opt[0]):
                return opt
        print(f"Please type one of: {options_display}")


def ending_escape():
    """Ending: You escape the haunted library safely."""
    print("\n--- Ending: The Morning Light ---")
    print("You pry open the heavy doors and step out as dawn breaks.")
    print("The library's whispers fade as you breathe the morning air. You made it out.")
    print("You escaped. Congratulations!\n")
    prompt_restart()


def ending_trapped():
    """Ending: You are trapped forever in the library."""
    print("\n--- Ending: Stacks of Silence ---")
    print("The floor gives way to rows of endless shelves. The exit you remember no longer exists.")
    print("You realize the library never lets its visitors leave. You are a new whisper among the stacks.")
    print("You are trapped forever.\n")
    prompt_restart()


def ending_join_spirits():
    """Ending: You join the library spirits."""
    print("\n--- Ending: Keeper of Tomes ---")
    print("A spectral librarian smiles and places a cold hand on your shoulder.")
    print("You feel knowledge and memory flood your mind — the library has chosen a new guardian spirit.")
    print("You will guide future visitors in whispers and warnings.\n")
    prompt_restart()


def ending_guardian():
    """Ending: You become the living guardian and leave with a blessing."""
    print("\n--- Ending: Librarian's Blessing ---")
    print("You resist the darkness, but bargain with the spirit: protection for one who will maintain the books.")
    print("You leave the building at sunrise carrying an old key and the quiet duty of guarding a single secret shelf.")
    print("You live on, changed but respected by those who know the library's ways.\n")
    prompt_restart()


def prompt_restart():
    """Ask the player if they want to play again or quit."""
    choice = get_choice(
        "Play again or Quit? Type 'play' to restart or 'quit' to exit", ["play", "quit"])
    if choice == "play":
        print("\nRestarting the adventure...\n")
        start()
    else:
        print("Thank you for playing. Goodbye.")
        sys.exit()

# Scene functions below represent rooms and choices.


def attic_scene():
    """
    Attic: Third level of choices possible here.
    Player chose to go to attic by certain earlier choices.
    """
    print("\nYou climb a narrow ladder into the attic. Dust motes swirl in candlelight.")
    choice = get_choice("Do you 'search' the chest or 'listen' to the rafters", [
                        "search", "listen"])
    if choice == "search":
        print("Inside the chest you find a glowing, leather-bound ledger.")
        choice2 = get_choice(
            "Do you 'open' the ledger or 'close' it and leave", ["open", "close"])
        if choice2 == "open":
            # Ending: join spirits (mystical fate)
            ending_join_spirits()
        else:
            # Ending: escape with knowledge (guardian)
            ending_guardian()
    else:
        print("You sit in silence. The rafters creak and a voice murmurs secrets.")
        choice2 = get_choice(
            "Do you 'reply' to the voice or 'stay' silent", ["reply", "stay"])
        if choice2 == "reply":
            print(
                "The voice is kind and grateful for company; it points to a hidden hatch.")
            ending_guardian()
        else:
            print("Silence becomes a heavy thing. The attic closes in around you.")
            ending_trapped()


def basement_scene():
    """
    Secret Basement: deeper area, third level of choices.
    Has two distinct endings depending on choices.
    """
    print("\nA narrow staircase spirals down into a cold basement stacked with crates.")
    choice = get_choice(
        "Do you 'light' the candle you found or 'throw' it away", ["light", "throw"])
    if choice == "light":
        print("The candle reveals a map etched into the floor and an iron chest.")
        choice2 = get_choice(
            "Do you 'open' the chest or 'follow' the map's arrows", ["open", "follow"])
        if choice2 == "open":
            print("A sudden breeze snuffs the candle as a swarm of quiet figures rise.")
            # Ending: trapped among stacks
            ending_trapped()
        else:
            print("You follow the arrows and find a hidden backdoor leading outside.")
            # Ending: escape
            ending_escape()
    else:
        print("Without light you trip and fall. The darkness is patient.")
        # Ending: trapped
        ending_trapped()


def reading_room_scene():
    """
    Reading Room: second-level branch from foyer.
    Contains third level choices and endings.
    """
    print("\nYou step into the reading room. Rows of empty chairs face tall windows.")
    choice = get_choice(
        "Do you 'read' an open book on the table or 'call' out for anyone", ["read", "call"])
    if choice == "read":
        print("The book's words rearrange themselves into a single sentence aimed at you.")
        choice2 = get_choice("Do you 'accept' the book's invitation or 'close' it", [
                             "accept", "close"])
        if choice2 == "accept":
            print(
                "The letters lift from the page and swirl around you, lifting you through the ceiling.")
            # Leads to attic -> possible endings
            attic_scene()
        else:
            print("You slam the book shut. A librarian's shadow appears asking why you interrupted their favorite passage.")
            choice3 = get_choice("Do you 'apologize' or 'run'", [
                                 "apologize", "run"])
            if choice3 == "apologize":
                ending_guardian()
            else:
                ending_trapped()
    else:
        print("Your voice echoes. A soft chuckle replies from the stacks.")
        choice2 = get_choice("Do you 'approach' the voice or 'hide'", [
                             "approach", "hide"])
        if choice2 == "approach":
            print("You find a figure rearranging books into your name.")
            ending_join_spirits()
        else:
            print(
                "Hiding doesn't help; darkness finds you even in the shadow of the chairs.")
            ending_trapped()


def stacks_scene():
    """
    Stacks: second-level branch from foyer.
    Allows exploring shelving (level 3 choices).
    """
    print("\nYou slip between tall stacks of books. The aisles fold deeper than they should.")
    choice = get_choice("Do you 'search' the shelves for a clue or go 'deeper' into the stacks", [
                        "search", "deeper"])
    if choice == "search":
        print("You find a loose volume that contains a small brass key.")
        choice2 = get_choice(
            "Do you 'take' the key or 'leave' it", ["take", "leave"])
        if choice2 == "take":
            print(
                "The key warms in your palm and a hidden door swings open revealing stairs down.")
            basement_scene()
        else:
            print("You leave the key. A whisper scolds you for your indecision.")
            ending_trapped()
    else:
        print("A map on the floor shows a route to the attic and to a secret basement.")
        choice2 = get_choice("Do you go to the 'attic' or the 'basement' on the map", [
                             "attic", "basement"])
        if choice2 == "attic":
            attic_scene()
        else:
            basement_scene()


def foyer():
    """
    Foyer: first scene after entering the library (level 2 choices).
    Player chose to enter at the start, now chooses left/right.
    """
    print("\nYou step into the foyer of the haunted library. The door shuts behind you with a soft click.")
    choice = get_choice(
        "Do you go 'left' toward the stacks or 'right' toward the reading room", ["left", "right"])
    if choice == "left":
        stacks_scene()
    else:
        reading_room_scene()


def start():
    """
    Start: introduction and first-level choice (Enter or Leave).
    This is the game's entry point.
    """
    print("Welcome to the Haunted Library — a Choose Your Own Adventure.")
    print("You stand beneath a stone arch at the library's entrance. The air smells of old paper and rain.")
    choice = get_choice(
        "Do you 'enter' the library or 'leave' and walk away", ["enter", "leave"])
    if choice == "leave":
        print("\nYou decide it's safer to leave. As you walk away, a cold wind follows and the library's light goes out.")
        ending_escape()
    else:
        foyer()


if __name__ == "__main__":
    start()
