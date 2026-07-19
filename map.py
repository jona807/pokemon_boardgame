def show_map(current_player_position):
    row = ["#", "#", "#", "#", "#", "#", "#", "#", "#", "#"]
    row[current_player_position] = "P1"
    print(" ".join(row))
    x = input("Press Enter to continue...")