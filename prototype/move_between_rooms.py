"""Module Six Milestone starter for the simplified movement prototype."""

# A dictionary for the simplified dragon text game.
# The dictionary links a room to other rooms.
rooms = {
    "Great Hall": {"south": "Bedroom"},
    "Bedroom": {"north": "Great Hall", "east": "Cellar"},
    "Cellar": {"west": "Bedroom"},
}


# Set the player's starting room.
current_room = "Great Hall"

# Continue playing until the player exits.
while current_room != "exit":
    print("You are in the", current_room)
    command = input("Enter your move: ").strip().lower()

    # Check if the player wants to exit.
    if command == "exit":
        current_room = "exit"

    # Check for a movement command
    elif command.startswith("go "):
        direction = command[3:]

        if direction in rooms[current_room]:
            current_room = rooms[current_room][direction]
        else:
            print("You cannot go that way!")

    # Handle invalid commands.
    else:
        print("Invalid command!")

# Display the ending message.
print("Thanks for playing!")

# TODO: Run and debug all milestone cases in prototype/README.md.
