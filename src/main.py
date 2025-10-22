from fastapi import APIRouter,FastAPI

app = FastAPI()
router = APIRouter()

@app.get("/")
def root():
    return {"message": "API Oryon opérationnelle 🚀"}

