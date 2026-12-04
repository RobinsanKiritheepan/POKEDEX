from db.database import get_connection
from schemas.pokemon import PokemonType


def get_type_by_name(name: str):
    connexion = get_connection()
    cursor = connexion.cursor()
    cursor.execute("SELECT * FROM pokemon_types WHERE name = ?", (name,))
    ligne = cursor.fetchone()
    connexion.close()
    if ligne is None:
        return None
    return PokemonType(id=ligne["id"], name=ligne["name"], name_fr=ligne["name_fr"])


def insert_type(pokemon_type: PokemonType):
    connexion = get_connection()
    cursor = connexion.cursor()
    cursor.execute("INSERT INTO pokemon_types (id, name, name_fr) VALUES (?, ?, ?)",
                   (pokemon_type.id, pokemon_type.name, pokemon_type.name_fr))
    connexion.commit()
    connexion.close()
