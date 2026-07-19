import subprocess

def show_menu(option):
    option = 0
    while option < 1 or option > 4:
        subprocess.run("cls", shell=True)
        try:
            option = int(input("""
                        1.- Roll the dice
                        2.- See Map.
                        3.- See pokemons.
                        4.- Surrender.
                        """))
        except ValueError:
            print("Please enter a valid option.")
            x = input("Press Enter to continue...")
    
    return option