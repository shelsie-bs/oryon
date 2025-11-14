from fastapi import FastAPI
from app.accesAuxDonnes.database import create_connection

import os

from app.interface.routers import router_rechercher_article

app = FastAPI()

@app.get("/")
def root():
    return {"message": "API Oryon opérationnelle"}


@app.get("/db-test")
def test_db():
    conn = create_connection()
    if conn:
        return {"message": "Connexion MySQL"}
    
app.include_router(router_rechercher_article.router)