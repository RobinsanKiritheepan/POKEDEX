from services.pokemon_service import scan_pokemon
from fastapi import FastAPI, HTTPException, Depends
from fastapi.responses import JSONResponse
import requests
from schemas.pokemon import Pokemon
from repositories.pokemon_repository import get_pokemon_by_number, get_all_pokemons, delete_pokemon
from core.security import verify_token


app = FastAPI()

@app.get("/health")
def read_health():
    return {"status": "ok"}

@app.get("/pokemons/{number}", response_model=Pokemon)
def read_pokemon(number: int):
    pokemon = get_pokemon_by_number(number)
    if pokemon is None:
        raise HTTPException(status_code=404, detail="Pokemon not found")
    return pokemon

@app.get("/pokemons", response_model=list[Pokemon])
def read_pokemons():
    return get_all_pokemons()

@app.get("/pokemons/{number}/scan", response_model=Pokemon, dependencies=[Depends(verify_token)])
def scan(number: int):
    try:
        pokemon = scan_pokemon(number)
    except requests.HTTPError:
        raise HTTPException(status_code=404, detail="Pokemon not found")
    if pokemon is None:
        raise HTTPException(status_code=404, detail="Pokemon already scanned")
    return pokemon


# j'ai rajouter car j'ai eu probleme avec mes donnees que j'ai mit pour tester la base de donnees, j'ai eu une erreur JSON 
#car sa essayer convertir un string...
@app.delete("/pokemons/{number}")
def remove_pokemon(number: int):
    if delete_pokemon(number) == 0:
        raise HTTPException(status_code=404, detail="Pokemon not found")
    return {"status": "deleted", "number": number}