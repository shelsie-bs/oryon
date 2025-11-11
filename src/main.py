from fastapi import FastAPI
from app.accesAuxDonnes.database import create_connection

import os

app = FastAPI()

@app.get("/")
def root():
    return {"message": "API Oryon opérationnelle"}


@app.get("/db-test")
def test_db():
    conn = create_connection()
    if conn:
        return {"message": "Connexion MySQL"}