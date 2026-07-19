import menu
import map
import move
import pokemons

action = 0
current_player_1_position = 0
player_1_pokemons = {}

while True:
    action = menu.show_menu(action)
    if action == 1:
        current_player_1_position = move.roll_to_move(current_player_1_position)
        map.show_map(current_player_1_position)
        pokemons.pokemon_encounter()
    elif action == 2:
        map.show_map(current_player_1_position)