from fastapi import APIRouter, HTTPException
from app.services.models.model_vente import VenteBase
from app.services.vente_service import VenteService
from app.accesAuxDonnes.dao import article_dao
from app.accesAuxDonnes.dao import vente_dao

router = APIRouter(prefix="/ventes", tags=["Ventes"])
service = VenteService(vente_dao, article_dao)

@router.get("/")
def get_sales():
    return service.list_sales()

@router.get("/{id}")
def get_sale(id: int):
    sale = service.get_sale_by_id(id)
    if not sale:
        raise HTTPException(status_code=404, detail="Vente introuvable")
    return sale

@router.post("/")
def create_sale(vente: VenteBase):
    try:
        return service.create_sale(vente)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.delete("/{id}")
def delete_sale(id: int):
    return service.delete_sale(id)
