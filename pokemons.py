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
    key, value = list(pink_pokemons.items())[random_pokemon]
    print(f"A {key} {value} appeared")
    option = input("1.- Catch Pokemon\n2.- Run Away\n")
    if option == "1":
        x = input("Press Enter to roll the dice...")
        catch_roll = random.randint(1, 6)
        print(f"Player rolled a {catch_roll}")
        if catch_roll >= value["catch_roll"]:
            print(f"Player caught {key}")
            input("Press Enter to continue...")
            return {key: value}      # Return a dictionary
        else:
            print("Pokemon ran away")
            input("Press Enter to continue...")
            return {}
    print("Player ran away")
    input("Press Enter to continue...")
    return {}