"""Project Two starter for the student's text-based adventure game."""

# Jackie Osorio


def show_instructions():
    """Display the game objective and available commands."""
    print(" The Witches' Coven")
    print("Collect all 6 items to defeat High Priestess Cora.")
    print("Move commands: go north, go south, go east, go west")
    print("Add to inventory: get item name")


def show_status(current_room, inventory, rooms):
    """Display the player's current game status."""
    print("You are in the", current_room)
    print("Inventory:", inventory)

    if "item" in rooms[current_room]:
        print("You see a", rooms[current_room]["item"])
    print("---------------------------")


def main():
    """Run the main gameplay loop."""
    rooms = {
        "Swamp Entrance": {
            "west": "Apothecary",
            "north": "Ritual Circle"
        },
        "Apothecary": {
            "east": "Swamp Entrance",
            "north": "Forbidden Library",
            "item": "Protection Potion"
        },
        "Forbidden Library": {
            "south": "Apothecary",
            "north": "Moonlight Garden",
            "item": "Ancient Grimoire"
        },
        "Moonlight Garden": {
            "south": "Forbidden Library",
            "east": "Crystal Cavern",
            "item": "Moonflower"
        },
        "Crystal Cavern": {
            "west": "Moonlight Garden",
            "east": "Ancient Cemetery",
            "item": "Moonstone"
        },
        "Ancient Cemetery": {
            "west": "Crystal Cavern",
            "south": "Witch's Cottage",
            "item": "Silver Amulet"
        },
        "Witch's Cottage": {
            "north": "Ancient Cemetery",
            "west": "Ritual Circle",
            "item": "Sacred Wand"
        },
        "Ritual Circle": {
            "south": "Swamp Entrance",
            "east": "Witch's Cottage"
        }
    }

    current_room = "Swamp Entrance"

    inventory = []

    show_instructions()

    # Main gameplay loop
    while True:
        show_status(current_room, inventory, rooms)
        command = input("Enter your move: ").strip().lower()
        # Handle movement commands
        if command.startswith("go "):
            direction = command[3:]

            if direction in rooms[current_room] and direction != "item":
                current_room = rooms[current_room][direction]
            else:
                print("You cannot go that way.")

        # Handle item collection
        elif command.startswith("get "):
            item = command[4:]

            if "item" in rooms[current_room]:
                if item == rooms[current_room]["item"].lower():
                    inventory.append(rooms[current_room]["item"])
                    del rooms[current_room]["item"]
                    print("Item collected!")
                else:
                    print("That item is not in this room.")
            else:
                print("There is no item to collect.")

        else:
            print("Invalid command. Try again.")

        # Check winning and losing conditions
        if current_room == "Ritual Circle":
            if len(inventory) == 6:
                print("Congratualtions! You have defeated High Priestess Cora!")
            else:
                print("High Priestess Cora defeated you. Game over!")
            break
    print("Thanks for playing!")

if __name__ == "__main__":
    main()
