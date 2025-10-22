from fastapi import APIRouter,FastAPI

import os, requests


app = FastAPI()
router = APIRouter()

@app.get("/")
def root():
    return {"message": "API Oryon opérationnelle 🚀"}

@router.get("/utilisateurs/", tags=["utilisateurs"])
def read_users():
    reponse = requests.get("https://caa3fd0c-6fb4-440a-a0c3-584a34f21fef.mock.pstmn.io/users")
    return reponse.json()

@router.get("/utilisateurs/{id}", tags=["utilisateur"])
async def read_users(id :int ):
    reponse = requests.get(f"https://caa3fd0c-6fb4-440a-a0c3-584a34f21fef.mock.pstmn.io/users/{id}")
    return reponse.json()

async def read_users():
    reponse = requests.get("https://caa3fd0c-6fb4-440a-a0c3-584a34f21fef.mock.pstmn.io/users")
    return reponse.json()

async def read_users():
    reponse = requests.get("https://caa3fd0c-6fb4-440a-a0c3-584a34f21fef.mock.pstmn.io/users")
    return reponse.json()

async def read_users():
    reponse = requests.get("https://caa3fd0c-6fb4-440a-a0c3-584a34f21fef.mock.pstmn.io/users")
    return reponse.json()

app.include_router(router)
