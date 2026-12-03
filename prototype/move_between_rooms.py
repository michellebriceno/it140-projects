"""Module Six Milestone starter for the simplified movement prototype."""

# A dictionary for the simplified dragon text game.
# The dictionary links a room to other rooms.
rooms = {
    'Backyard': {'east': 'bedroom number 2', 'south': 'bedroom', 'west': 'kitchen', 'south': 'livingroom'},
    'office': {'south': 'bedroom number 2'},
    'bedroom': {'north': 'Backyard', 'west': 'livingroom'},
    'bedroom number 2': {'north': 'office', 'west': 'Backyard', 'south': 'bedroom'},
    'livingroom': {'north': 'Backyard', 'east': 'bedroom', 'west': 'meditation room'},
    'bathroom': {'south': 'kitchen'},
    'kitchen': {'south': 'meditation room', 'east': 'Backyard'}
}



# TODO: current_room = 'Backyard'

# TODO: Create the gameplay loop required by the milestone.
# Within the loop, complete the required behavior in small steps:
#   1. Display the current room.
       while current_room != 'exit':
    print(f"\nYou are currently in the {current_room}.")
    command = input("Enter a command (e.g., 'go north', 'go south', 'go east', 'go west', or 'exit'): ").strip().lower()
           
#   2. Prompt for a movement command or "exit".
       if command == 'exit':
        current_room = 'exit'
        print("Exiting the game. SCRAM!")

#   3. Branch for a valid move, exit, or invalid input.
       elif command.startswith('go '):
        direction = command[3:].strip()
        if current_room in rooms and direction in rooms[current_room]:
            current_room = rooms[current_room][direction]

#   4. Update the room only after a valid movement command.
       else:
            print("You can't go that way.")

#   5. Continue until the required exit condition is reached.
       else:
        print("Invalid command. Try 'go <direction>' (north, south, east, west) or 'exit'.")


# TODO: Run and debug all milestone cases in prototype/README.md.
