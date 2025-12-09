from typing import Union
from fastapi import APIRouter, Body, Cookie, Depends, HTTPException, Response
from fastapi.responses import JSONResponse
from fastapi.security import OAuth2PasswordRequestForm
from pydantic import BaseModel
from app.interfaces.model_view.model_view_token import TokenView
from app.interfaces.model_view.model_view_user import UserView
from app.services import utilisateur_service
from app.services.auth_service import authenticate_and_issue_token
from app.services.models import model_utilisateur
from app.services.models.model_utilisateur import UtilisateurBase, UtilisateurCreate, convert_to_user_view
from app.services.utilisateur_service import UtilisateurService

router = APIRouter(prefix="/utilisateurs", tags=["Utilisateurs"])
service = UtilisateurService()

@router.post("/login", summary="Login a user")
def login_user(response: Response, form_data: OAuth2PasswordRequestForm = Depends()) -> TokenView:
    token_data = authenticate_and_issue_token(email=form_data.username, password=form_data.password)

    response.set_cookie(
        key="access_token",
        value=token_data.access_token, 
        httponly=True,       
        samesite="lax",      
        # secure=True,       
        max_age=3600,        
    )

    response.set_cookie(
        key="refresh_token", 
        value=token_data.refresh_token, 
        httponly=True,
        samesite="lax",
        max_age=7 * 24 * 3600, 
        # secure=True,
    )

    return token_data

@router.post("/logout", 
             summary="Déconnecte l'utilisateur en supprimant les jetons.",
             dependencies=[Depends(service.get_current_user)])
def logout_user(response: Response):
    response.delete_cookie(
        key="access_token",
        httponly=True,
        samesite="lax",
    )
    
    response.delete_cookie(
        key="refresh_token",
        httponly=True,
        samesite="lax",
        # secure=True, # Décommenter en prod
    )
     
    return {"message": "Déconnexion réussie"}

@router.post("/register", status_code=201, summary="Register a new user")
def register_user(user: UtilisateurCreate) -> UserView:
    return convert_to_user_view(create_user(user))

@router.post("/refresh", status_code=200, summary="Refresh access token")
def refresh_token(
    response: Response,
    refresh_token_cookie: Union[str, None] = Cookie(default=None, alias="refresh_token")
) -> TokenView:
    
    if not refresh_token_cookie:
        raise HTTPException(
            status_code=401,
            detail="Refresh token manquant."
        )
    
    new_access = utilisateur_service.refresh_access_token(refresh_token_cookie)
    
    response.delete_cookie(
        key="refresh_token",
        httponly=True,
        samesite="lax",
        # secure=True, # activer en production
    )
    
    response.set_cookie(
        key="access_token",
        value=new_access,
        httponly=True,
        samesite="lax",
        max_age=3600,  
    )
    
    return TokenView(
        access_token=new_access,
        token_type="bearer",
        refresh_token=None  
    )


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
    
@router.put("/{user_id}/statut",
            summary="Mettre à jour le statut d'un utilisateur (ADMIN seulement)")
def update_user_status(
    user_id: int,
    statut: bool,
    current_user: model_utilisateur.Utilisateur = Depends(service.get_current_user)
):

    if current_user.role != "admin":
        raise HTTPException(
            status_code=403,
            detail="Seul un administrateur peut changer le statut d'un autre utilisateur."
        )

    try:
        return service.update_statut_user( user_id, statut)

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erreur serveur : {str(e)}")

@router.delete("/{id}",
            summary="Delete a user (ADMIN ONLY)",
            dependencies=[Depends(require_admin)]) 
def delete_user(id: int):
    deleted = service.delete_user(id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Utilisateur introuvable")
    return {"message": "Utilisateur supprimé avec succès"}

