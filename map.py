def show_map(current_player_position):
    row = ["Pallet_town", "R1", "R2", "Green_city", "R3", "R4", "R5", "R6", "R7", "Celest_city"]
    print(f"Player landed in {row[current_player_position]}")
    row[current_player_position] = "Player_1"
    print(" ".join(row))
    #x = input("Press Enter to continue...")