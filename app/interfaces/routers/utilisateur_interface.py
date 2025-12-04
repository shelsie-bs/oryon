from fastapi import APIRouter, Cookie, Depends, Form, HTTPException, Request
from fastapi.security import OAuth2PasswordRequestForm
from app.interfaces.model_view.model_view_token import TokenView
from app.interfaces.model_view.model_view_user import UserView
from app.services.auth_service import authenticate_and_issue_token
from app.services.models import model_utilisateur
from app.services.models.model_utilisateur import UtilisateurBase, UtilisateurCreate, convert_to_user_view
from app.services.utilisateur_service import UtilisateurService

router = APIRouter(prefix="/utilisateurs", tags=["Utilisateurs"])
service = UtilisateurService()

@router.post("/login", summary="Login a user")
def login_user(form_data: OAuth2PasswordRequestForm = Depends()) -> TokenView:
    return authenticate_and_issue_token(email=form_data.username, password=form_data.password)

@router.post("/register", status_code=201, summary="Register a new user")
def register_user(user: UtilisateurCreate) -> UserView:
    return convert_to_user_view(service.create_user(user))
"""
@router.post("/token/refresh")
def refresh_token(refresh_token: str = Cookie(None)):
    if not refresh_token:
        raise HTTPException(status_code=400, detail="Refresh token missing")
    new_access = service.refresh_access_token(refresh_token)
    return {"access_token": new_access}
@router.post("/token/refresh")
def refresh_token(token_data: TokenView):
    if not token_data.refresh_token:
        raise HTTPException(status_code=400, detail="Refresh token missing")
    
    new_access = service.refresh_access_token(token_data.refresh_token)
    return {"access_token": new_access}
"""



def require_admin(current_user: model_utilisateur.Utilisateur = Depends(service.get_current_user)):
    if current_user.role != "admin":
        raise HTTPException(
            status_code=403,
            detail="Seul un administrateur peut effectuer cette action"
        )
    return current_user

@router.get("/me", response_model=model_utilisateur.Utilisateur)
def me(current_user: model_utilisateur.Utilisateur = Depends(service.get_current_user)):
    return current_user

@router.get("/list",
            summary="List users (requires auth)",
            dependencies=[Depends(service.get_current_user)])
def get_users() -> list[UserView]:
    return service.list_users()


@router.get("/")
def get_users():
    return service.list_users()

@router.get("/{id}",
            summary="Get user by id (requires auth)",
            dependencies=[Depends(service.get_current_user)])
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

@router.delete("/{id}",
            summary="Delete a user (ADMIN ONLY)",
            dependencies=[Depends(require_admin)])   # 🔥 SEUL ADMIN
def delete_user(id: int):
    deleted = service.delete_user(id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Utilisateur introuvable")
    return {"message": "Utilisateur supprimé avec succès"}

