Name: "Sydney Brown"

rooms = {
    'Grand Foyer': {'East': 'Ballroom'},
    'Ballroom': {'West': 'Grand Foyer', 'North': 'Hall of Mirrors', 'South': 'Vault Room'},
    'Hall of Mirrors': {'East': 'Armory', 'South': 'Ballroom'},
    'Armory': {'West': 'Hall of Mirrors'},
    'Vault Room': {'North': 'Ballroom', 'East': 'Tower Stairwell'},
    'Tower Stairwell': {'West': 'Vault Room'},
    'Courtyard': {'East': 'Dungeon'},
    'Dungeon': {'West': 'Courtyard'}
}

current_room = "Grand Foyer"
exit_room = "exit"

print("Welcome to the Dragon Text Game!")
print("You can move between rooms or type 'exit' to quit the game.")

while current_room != exit_room:
    print(f"\nYou are currently in the {current_room}")
    command = input("Enter a command (move or exit): ").strip().lower()

    if command == "exit":  # Exit the game
        current_room = exit_room
    elif command == "move":
        direction = input("Which direction would you like to go? (North, South, East, West): ").strip().capitalize()
        if direction in rooms[current_room]:
            current_room = rooms[current_room][direction]
        else:
            print("You can't go that way!")
    else:
        print("Invalid command. Please enter 'move' or 'exit'.")

print("\nThanks for playing!")