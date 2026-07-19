import random

pink_pokemons = {"Jigglypuff": {"catch_roll": 2, "attack_power": 1}
                 , "Meowth": {"catch_roll": 2, "attack_power": 1}
                 , "Psyduck": {"catch_roll": 2, "attack_power": 1}
                 , "Snorlax": {"catch_roll": 2, "attack_power": 1}
                 , "Gengar": {"catch_roll": 2, "attack_power": 1}
                 , "Charmander": {"catch_roll": 2, "attack_power": 1}
                 , "Bulbasaur": {"catch_roll": 2, "attack_power": 1}
                 , "Squirtle": {"catch_roll": 2, "attack_power": 1}
                 , "Eevee": {"catch_roll": 2, "attack_power": 1}
                 , "Pikachu": {"catch_roll": 2, "attack_power": 1}
                 }

#print(list(pink_pokemons.items())[1][0])

def pokemon_encounter():
    random_pokemon = random.randint(0, len(pink_pokemons) - 1)
    print(f"Player landed on {list(pink_pokemons.items())[random_pokemon]}")
    option = input("1.- Catch Pokemon\n2.- Run Away\n")

    if option == "1":
        print(f"player catched {list(pink_pokemons.items())[random_pokemon][0]}")
    else:
        print(f"player ran away")
    x = input("Press Enter to continue...")