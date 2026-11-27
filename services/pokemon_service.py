from clients.pokeapi import get_pokemon_from_api, get_species_from_api
from repositories.pokemon_repository import get_pokemon_by_number, insert_pokemon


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
        parent_number = int(parent["url"].rstrip("/").split("/")[-1])
        if parent_number <= 151:
            evolves_from_number = parent_number

    pokemon = {
        "number": data["id"],
        "name": data["name"],
        "name_fr": name_fr,
        "types": [t["type"]["name"] for t in data["types"]],
        "image_url": data["sprites"]["front_default"],
        "height": data["height"] * 10,
        "weight": data["weight"] * 100,
        "evolves_from_number": evolves_from_number,
    }

    # Règle 4 : enregistrer, puis renvoyer la fiche
    insert_pokemon(pokemon)
    return pokemon