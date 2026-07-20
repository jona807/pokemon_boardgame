import menu
import map
import move
import pokemons

action = 0
current_player_1_position = 0
player_1_pokemons = {}

while True:
    action = menu.show_menu(action, current_player_1_position)
    if action == 1:
        current_player_1_position = move.roll_to_move(current_player_1_position)
        map.show_map(current_player_1_position)
        player_1_pokemons.update(pokemons.pokemon_encounter())
    if action == 2:
        for pokemon, stats in player_1_pokemons.items():
            print(f"{pokemon}: {stats}")
        input("Press Enter to continue...")
    if action == 3:
        print("Player surrendered. Game Over.")
        break