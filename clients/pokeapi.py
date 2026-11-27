import requests


def get_pokemon_from_api(number: int):
    url = f"https://pokeapi.co/api/v2/pokemon/{number}"
    response = requests.get(url)
    response.raise_for_status()
    return response.json()

def get_species_from_api(number: int):
    response = requests.get(f"https://pokeapi.co/api/v2/pokemon-species/{number}")
    response.raise_for_status()
    return response.json()

def get_type_from_api(type_name: str):
    response = requests.get(f"https://pokeapi.co/api/v2/type/{type_name}")
    response.raise_for_status()
    return response.json()