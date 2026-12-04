from clients.pokeapi import get_pokemon_from_api, get_species_from_api, get_type_from_api
from repositories.pokemon_repository import get_pokemon_by_number, insert_pokemon
from repositories.type_repository import get_type_by_name, insert_type
from schemas.pokemon import PokemonType


def get_type_name_fr(type_name: str):
    # Déjà en cache ? On le prend dans SQLite
    cached = get_type_by_name(type_name)
    if cached is not None:
        return cached.name_fr

    # Sinon : on demande à PokéAPI, puis on l'enregistre
    data = get_type_from_api(type_name)
    name_fr = type_name   # secours : nom anglais
    for entry in data["names"]:
        if entry["language"]["name"] == "fr":
            name_fr = entry["name"]
            break
    insert_type(PokemonType(id=data["id"], name=type_name, name_fr=name_fr))
    return name_fr


def scan_pokemon(number: int):
    # Règle 1 : pas de doublon
    if get_pokemon_by_number(number) is not None:
        return None

    # Règle 2 : récupérer les données externes
    data = get_pokemon_from_api(number)
    species = get_species_from_api(number)

    # Règle 3 : normaliser (partie 11)
    name_fr = data["name"]
    for entry in species["names"]:
        if entry["language"]["name"] == "fr":
            name_fr = entry["name"]
            break

    evolves_from_number = None
    parent = species["evolves_from_species"]
    if parent is not None:
        # l'url ressemble a https://pokeapi.co/api/v2/pokemon-species/25/
        morceaux = parent["url"].split("/")
        parent_number = int(morceaux[6])
        if parent_number <= 151:
            evolves_from_number = parent_number

    types = []
    for t in data["types"]:
        types.append(get_type_name_fr(t["type"]["name"]))

    pokemon = {
        "number": data["id"],
        "name": data["name"],
        "name_fr": name_fr,
        "types": types,
        "image_url": data["sprites"]["front_default"],
        "height": data["height"] * 10,
        "weight": data["weight"] * 100,
        "evolves_from_number": evolves_from_number,
    }

    # Règle 4 : enregistrer, puis renvoyer la fiche
    insert_pokemon(pokemon)
    return pokemon