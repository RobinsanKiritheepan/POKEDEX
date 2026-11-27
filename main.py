from services.pokemon_service import scan_pokemon
from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
import requests
from schemas.pokemon import Pokemon

app = FastAPI()

@app.get("/health")
def read_health():
    return {"status": "ok"}


@app.get("/pokemons/{number}")
def read_pokemon(number: int):
    URL = f"https://pokeapi.co/api/v2/pokemon/{number}"
    appel_pokeAPI = requests.get(URL)
    if appel_pokeAPI.status_code == 200:
        data = appel_pokeAPI.json()
        return {
            "number": data["id"],
            "name": data["name"],
            "height": data["height"],
            "weight": data["weight"],
        }
    else:
        raise HTTPException(status_code=404, detail="Pokemon not found")


@app.get("/pokemons/{number}/scan", response_model=Pokemon)
def scan(number: int):
    try:
        pokemon = scan_pokemon(number)
    except requests.HTTPError:
        raise HTTPException(status_code=404, detail="Pokemon not found")
    if pokemon is None:
        raise HTTPException(status_code=404, detail="Pokemon already scanned")
    return pokemon
