#Name: Sydney A. Brown
# Dictionary linking rooms to one another and placing items in specific rooms
rooms = {
    'Grand Foyer': {'East': 'Ballroom'},
    'Ballroom': {'West': 'Grand Foyer', 'North': 'Hall of Mirrors', 'South': 'Vault Room', 'item': 'Lantern'},
    'Hall of Mirrors': {'East': 'Armory', 'South': 'Ballroom', 'item': 'Skeleton Key'},
    'Armory': {'West': 'Hall of Mirrors', 'item': 'Sword'},
    'Vault Room': {'North': 'Ballroom', 'East': 'Tower Stairwell'},
    'Tower Stairwell': {'West': 'Vault Room', 'item': 'Rope'},
    'Courtyard': {'East': 'Dungeon', 'item': 'Code Book'},
    'Dungeon': {'West': 'Courtyard', 'item': 'Treasure Map'}
}
def show_status(current_room, inventory):
    print("\n----------------------------")
    print(f"You are in the {current_room}")
    print(f"Inventory: {inventory}")
    if 'item' in rooms[current_room]:
        print(f"You see a {rooms[current_room]['item']}")
    print("----------------------------")
# Function to show game instructions
def show_instructions():
    print("Dragon Text Adventure Game")
    print("Collect 6 items to win the game, or be eaten by the dragon.")
    print("Move commands: go North, go South, go East, go West")
    print("Add to Inventory: get 'item name'")
    print("Type 'exit' to quit the game.")
def main():
    show_instructions()  # Show the game instructions at the start

    current_room = 'Grand Foyer'  # Starting room
    inventory = []  # Player inventory

    while True:
            show_status(current_room, inventory)  # Show player status
            command = input("Enter your move: ").strip().lower()  # Prompt for input

            # Handle movement
            if command.startswith("go"):
                direction = command.split()[1].capitalize()  # Extract the direction
                if direction in rooms[current_room]:
                    current_room = rooms[current_room][direction]
                else:
                    print("You can't go that way!")

            # Handle collecting items
            elif command.startswith("get"):
                if 'item' in rooms[current_room]:
                    item = rooms[current_room]['item']
                    if item not in inventory:
                        inventory.append(item)
                        print(f"You picked up the {item}!")
                        del rooms[current_room]['item']  # Remove item from the room
                    else:
                        print("You've already collected this item!")
                else:
                    print("There's nothing to pick up here!")

            # Handle invalid commands
            elif command == "exit":
                print("Thanks for playing! Goodbye!")
                break
            else:
                print("Invalid command. Use 'go [direction]' or 'get [item]'")

            # Check for win condition
            if len(inventory) == 6:
                print("\nCongratulations! You collected all the items and defeated the dragon!")
                print("Thanks for playing!")
                break
if __name__ == "__main__":
    main()