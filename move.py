import random

def roll_to_move(current_player_position):
    roll = random.randint(1, 6)
    current_player_position += roll
    if current_player_position > 9:
        current_player_position -= 9
    print(f"Player rolled a {roll}")
    x = input("press Enter to continue...")
    return current_player_position