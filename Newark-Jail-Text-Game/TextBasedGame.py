# Robert Mayabb
# Text-Based Game: Echoes of the Forgotten - The Newark Jail Haunting
# Define the rooms and items
rooms = {
    "Reception": {"North": "Warden's Office", "East": "Guard's Quarters", "West": "Library"},
    "Warden's Office": {"South": "Reception", "North": "Solitary Confinement", "item": "Warden's Diary"},
    "Guard's Quarters": {"West": "Reception", "East": "Mess Hall", "item": "Rusty Keys"},
    "Library": {"East": "Reception", "West": "Infirmary", "item": "Ancient Jail Records"},
    "Solitary Confinement": {"South": "Warden's Office", "North": "Execution Chamber", "item": "Prisoner's Scribbles"},
    "Mess Hall": {"West": "Guard's Quarters", "South": "Exercise Yard", "item": "Forgotten Inmate's Locket"},
    "Infirmary": {"East": "Library", "West": "Solitary Confinement", "item": "Old Medical Reports"},
    "Exercise Yard": {"North": "Mess Hall", "South": "Execution Chamber", "item": "Broken Shackles"},
    "Execution Chamber": {"North": "Solitary Confinement"}
}

# Define the villain's room
villain_room = "Execution Chamber"

# Set the starting room
current_room = "Reception"

# List to keep track of collected items
collected_items = []


# Function to display available directions and game status
def show_status():
    print(f"You are in the {current_room}.")

    if "item" in rooms[current_room]:
        item = rooms[current_room]['item']
        if item not in collected_items:
            print(f"You see a {item}.")

    print(f"Inventory: {', '.join(collected_items)}")
    print(f"Available directions: {', '.join(rooms[current_room])}")


# Function to handle player movement and update game state
def get_new_state(direction_from_user, current_room):
    if direction_from_user in rooms[current_room]:
        return rooms[current_room][direction_from_user]
    else:
        return current_room


# Main game loop
while current_room != villain_room:
    show_status()
    user_input = input("Enter the direction you want to go (or 'Exit' to quit): ").capitalize()

    if user_input == 'Exit':
        break

    current_room = get_new_state(user_input, current_room)

if set(collected_items) == {"Warden's Diary", "Rusty Keys", "Ancient Jail Records", "Prisoner's Scribbles",
                            "Forgotten Inmate's Locket", "Old Medical Reports", "Broken Shackles"}:
    print("Congratulations! You've collected all items and set the supernatural spirit free.")
    print("You've won the game!")
else:
    print("Not all items have been collected, and the spirit remains trapped.")
    print("You've lost the game.")