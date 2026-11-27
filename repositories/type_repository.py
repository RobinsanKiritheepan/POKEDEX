from db.database import get_connection
from schemas.pokemon import PokemonType


def get_type_by_name(name: str):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT id, name, name_fr FROM pokemon_types WHERE name = ?", (name,))
    row = cursor.fetchone()
    connection.close()
    if row is None:
        return None
    return PokemonType(id=row[0], name=row[1], name_fr=row[2])


def insert_type(pokemon_type: PokemonType):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("INSERT INTO pokemon_types (id, name, name_fr) VALUES (?, ?, ?)",
                   (pokemon_type.id, pokemon_type.name, pokemon_type.name_fr))
    connection.commit()
    connection.close()
