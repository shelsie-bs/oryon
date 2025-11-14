from fastapi import FastAPI
from app.accesAuxDonnes.database import create_connection
from app.interfaces.routers.article_interface import router as article_router
from app.interfaces.routers.utilisateur_interface import router as utilisateur_router
from app.interfaces.routers.reservation_interface import router as reservation_router
from app.interfaces.routers.vente_interface import router as vente_router

app = FastAPI(
    title="Oryon API ",
    description="API de gestion des utilisateurs, articles, ventes et réservations",
    version="1.0.0"
)

app.include_router(article_router)
app.include_router(utilisateur_router)
app.include_router(reservation_router)
app.include_router(vente_router)
@app.get("/")
def root():
    return {"message": "API Oryon opérationnelle",
        "endpoints": [
            "/articles",
            "/utilisateurs",
            "/reservations",
            "/ventes",
            "/db-test"
        ]
        }


@app.get("/db-test")
def test_db():
    conn = create_connection()
    if conn:
        return {"message": "Connexion MySQL"}