from fastapi import FastAPI, HTTPException, Header

TOKEN = "ENSEA2026"

# fonction du exo du correction 5 j'ai repris le meme juste transformer en fonction pour l'utiliser dans le main
def verify_token(authorization: str = Header(None)):
    print("Authorization:", authorization)
    if authorization != f"Bearer {TOKEN}":
        raise HTTPException(status_code=401, detail="Token invalide")

#avec la docs j'ai tester sa ne marche pas mais apparement c'est un problemme avec le docs donc je vais faire la partie 16
#pour voir si sa marche 

