import json
from db.database import get_connection


def get_pokemon_by_number(number: int):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("""
        SELECT number, name, name_fr, types, image_url, height, weight, evolves_from_number
        FROM pokemon WHERE number = ?
    """, (number,))
    row = cursor.fetchone()
    connection.close()
    if row is None:
        return None
    return {
        "number": row[0],
        "name": row[1],
        "name_fr": row[2],
        "types": json.loads(row[3]),   # texte JSON -> liste Python
        "image_url": row[4],
        "height": row[5],
        "weight": row[6],
        "evolves_from_number": row[7],
    }


def insert_pokemon(pokemon: dict):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("""
        INSERT INTO pokemon (number, name, name_fr, types, image_url, height, weight, evolves_from_number)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (pokemon["number"], pokemon["name"], pokemon["name_fr"],
          json.dumps(pokemon["types"], ensure_ascii=False),
          pokemon["image_url"], pokemon["height"], pokemon["weight"],
          pokemon["evolves_from_number"]))
    connection.commit()
    connection.close()
