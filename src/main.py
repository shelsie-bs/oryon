from fastapi import FastAPI
from app.accesAuxDonnes.database import create_connection

app = FastAPI(
    title="Oryon API ",
    description="API de gestion des utilisateurs, articles, ventes et réservations",
    version="1.0.0"
)


from app.interfaces.routers import article_interface
from app.interfaces.routers import utilisateur_interface
from app.interfaces.routers import reservation_interface
from app.interfaces.routers import vente_interface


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
    

app.include_router(article_interface.router)
app.include_router(vente_interface.router)
app.include_router(utilisateur_interface.router)
app.include_router(reservation_interface.router)