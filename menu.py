import subprocess
import map

def show_menu(option, current_player_position):
    option = 0
    while option < 1 or option > 4:
        subprocess.run("cls", shell=True)
        map.show_map(current_player_position)
        try:
            option = int(input("""
                        1.- Roll the dice
                        2.- See pokemons.
                        3.- Surrender.
                        """))
        except ValueError:
            print("Please enter a valid option.")
            #x = input("Press Enter to continue...")
    
    return option