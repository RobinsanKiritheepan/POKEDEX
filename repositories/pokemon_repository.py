import json
from db.database import get_connection


def get_pokemon_by_number(number: int):
    connexion = get_connection()
    cursor = connexion.cursor()
    cursor.execute("SELECT * FROM pokemon WHERE number = ?", (number,))
    pokemon = cursor.fetchone()
    connexion.close()
    if pokemon is None:
        return None
    pokemon = dict(pokemon)
    # JSON en liste
    print(pokemon)
    print(pokemon["types"])
    pokemon["types"] = json.loads(pokemon["types"])
    return pokemon


def insert_pokemon(pokemon: dict):
    connexion = get_connection()
    cursor = connexion.cursor()
    types_json = json.dumps(pokemon["types"], ensure_ascii=False)
    cursor.execute("""
        INSERT INTO pokemon (number, name, name_fr, types, image_url, height, weight, evolves_from_number)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (pokemon["number"], pokemon["name"], pokemon["name_fr"], types_json,
          pokemon["image_url"], pokemon["height"], pokemon["weight"], pokemon["evolves_from_number"]))
    connexion.commit()
    connexion.close()


def get_all_pokemons():
    connexion = get_connection()
    cursor = connexion.cursor()
    cursor.execute("SELECT * FROM pokemon ORDER BY number")
    resultats = cursor.fetchall()
    connexion.close()
    pokemons = []
    for ligne in resultats:
        pokemon = dict(ligne)
        pokemon["types"] = json.loads(pokemon["types"])
        pokemons.append(pokemon)
    return pokemons


def delete_pokemon(number: int):
    connexion = get_connection()
    cursor = connexion.cursor()
    cursor.execute("DELETE FROM pokemon WHERE number = ?", (number,))
    connexion.commit()
    nb_supprimes = cursor.rowcount
    connexion.close()
    return nb_supprimes