"""Module Six Milestone starter for the simplified movement prototype."""

# A dictionary for the simplified dragon text game.
# The dictionary links a room to other rooms.
rooms = {
    "Great Hall": {"south": "Bedroom"},
    "Bedroom": {"north": "Great Hall", "east": "Cellar"},
    "Cellar": {"west": "Bedroom"},
}


## Ciera Arellano
# IT 140 - Module Six Milestone
# Moving Between Rooms

# Dictionary linking each room to other rooms
rooms = {
    "Great Hall": {"south": "Bedroom"},
    "Bedroom": {"north": "Great Hall", "east": "Cellar"},
    "Cellar": {"west": "Bedroom"},
}

# Set the player's starting room
current_room = "Great Hall"

print("Welcome to the Dragon Text Game!")
print("Move commands: go north, go south, go east, go west")
print("Enter exit to end the game.")

# Gameplay loop
while current_room != "exit":

    # Display the player's current room
    print("\nYou are in the", current_room)

    # Get the player's command
    command = input("Enter your move: ").strip().lower()

    # Check whether the player wants to exit
    if command == "exit":
        current_room = "exit"

    # Check for a movement command
    elif command.startswith("go "):
        direction = command[3:].strip()

        # Validate the direction and update the room
        if direction in rooms[current_room]:
            current_room = rooms[current_room][direction]
        else:
            print("You cannot go that way!")

    # Handle invalid commands
    else:
        print("Invalid command. Please try again.")

# Display a message when the game ends
print("Thank you for playing!") TODO: Set the player's starting room for the simplified prototype.

# TODO: Create the gameplay loop required by the milestone.
# Within the loop, complete the required behavior in small steps:
#   1. Display the current room.
#   2. Prompt for a movement command or "exit".
#   3. Branch for a valid move, exit, or invalid input.
#   4. Update the room only after a valid movement command.
#   5. Continue until the required exit condition is reached.

# TODO: Run and debug all milestone cases in prototype/README.md.
