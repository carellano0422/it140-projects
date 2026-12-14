       # Ciera Arellano
# IT 140 - Project Two


def show_instructions():
    """Display the game objective and available commands."""
    print('The Curse of the Enchanted Kingdom')
    print('Collect all six magical items before confronting Morgana!')
    print('Move commands: go north, go south, go east, go west')
    print('Add to inventory: get <item name>')


def show_status(current_room, inventory, rooms):
    """Display the current room, inventory, and available item."""
    print('\nYou are in the', current_room)
    print('Inventory:', inventory)
    if 'item' in rooms[current_room]:
        print('You see a', rooms[current_room]['item'])
    print('--------------------')
def main():
    """Run the main gameplay loop."""
    # Link rooms and their collectible items.
    rooms = {
        'Grand Entrance': {'north': 'Royal Library', 'south': 'Crystal Cavern',
                           'east': 'Potion Room', 'west': 'Enchanted Garden'},
        'Royal Library': {'south': 'Grand Entrance', 'east': 'Dark Throne Room',
                          'item': 'Spell Book'},
        'Enchanted Garden': {'east': 'Grand Entrance', 'south': 'Royal Armory',
                             'item': 'Magical Rose'},
        'Potion Room': {'west': 'Grand Entrance', 'south': 'Forgotten Tower',
                        'item': 'Healing Potion'},
        'Royal Armory': {'north': 'Enchanted Garden', 'item': 'Enchanted Sword'},
        'Crystal Cavern': {'north': 'Grand Entrance', 'east': 'Forgotten Tower',
                           'item': 'Crystal Gem'},
        'Forgotten Tower': {'north': 'Potion Room', 'west': 'Crystal Cavern',
                            'item': 'Golden Amulet'},
        'Dark Throne Room': {'west': 'Royal Library'},
    }
    current_room = 'Grand Entrance'
    inventory = []
    required_items = 6
    show_instructions()

    while True:
        # Entering the villain room determines the outcome.
        if current_room == 'Dark Throne Room':
            print('\nYou are in the Dark Throne Room.')
            if len(inventory) == required_items:
                print('Congratulations! You defeated Morgana and lifted the curse!')
            else:
                print('Morgana has defeated you. GAME OVER!')
            break

        show_status(current_room, inventory, rooms)
        command = input('Enter your move: ').strip().lower()

        # Validate movement before changing rooms.
        if command.startswith('go '):
            direction = command[3:].strip()
            if direction in ('north', 'south', 'east', 'west') and direction in rooms[current_room]:
                current_room = rooms[current_room][direction]
            else:
                print('You cannot go that way!')

        # Collect only the item available in the current room.
        elif command.startswith('get '):
            item = rooms[current_room].get('item')
            if item and command[4:].strip() == item.lower():
                inventory.append(item)
                del rooms[current_room]['item']
                print(item, 'added to your inventory!')
            else:
                print('That item is not available in this room.')
        else:
            print('Invalid command. Please try again.')

    print('Thank you for playing!')


if __name__ == '__main__':
    main()
