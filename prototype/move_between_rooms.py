# Ciera Arellano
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

    # Display the current room
    print("\nYou are in the", current_room)

    # Get the player's command
    command = input("Enter your move: ").strip().lower()

    # Handle the exit command
    if command == "exit":
        current_room = "exit"

    # Handle movement commands
    elif command.startswith("go "):
        direction = command[3:].strip()

        # Validate movement and update the room
        if direction in rooms[current_room]:
            current_room = rooms[current_room][direction]
        else:
            print("You cannot go that way!")

    # Handle invalid commands
    else:
        print("Invalid command. Please try again.")

# End the game
print("Thank you for playing!")
}


