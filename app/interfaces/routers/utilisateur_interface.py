from fastapi import APIRouter, HTTPException
from app.services.models.model_utilisateur import UtilisateurBase
from app.services.utilisateur_service import UtilisateurService

router = APIRouter(prefix="/utilisateurs", tags=["Utilisateurs"])
service = UtilisateurService()

@router.get("/")
def get_users():
    return service.get_all_users()

@router.get("/{id}")
def get_user(id: int):
    user = service.get_user_by_id(id)
    if not user:
        raise HTTPException(status_code=404, detail="Utilisateur introuvable")
    return user

@router.post("/")
def create_user(user: UtilisateurBase):
    try:
        return service.create_user(user)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.delete("/{id}")
def delete_user(id: int):
    return service.delete_user(id)
