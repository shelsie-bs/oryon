from fastapi import FastAPI

import os

app = FastAPI()

@app.get("/")
def root():
    return {"message": "API Oryon opérationnelle 🚀"}

