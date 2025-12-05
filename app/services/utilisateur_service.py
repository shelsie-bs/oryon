
from typing import List, Union

from fastapi import Cookie, Depends, HTTPException, Request
from fastapi.security import OAuth2PasswordBearer
from app.interfaces.model_view.model_view_user import UserView
from app.services.auth_service import get_password_hash, refresh_access_token, validate_token, verify_password
from app.services.models import model_utilisateur
from app.accesAuxDonnes.dao import utilisateur_dao

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/utilisateurs/login")

def get_current_token_combined(
    request: Request,
    token_cookie: Union[str, None] = Cookie(default=None, alias="access_token")
) -> str:
    if token_cookie:
        return token_cookie
    
    auth_header = request.headers.get("Authorization")
    if auth_header and auth_header.startswith("Bearer "):
        return auth_header.split(" ")[1]
        
    raise HTTPException(
        status_code=401,
        detail="Non authentifié. Jeton d'accès manquant.",
        headers={"WWW-Authenticate": "Bearer"},
    )

async def get_current_token_hybrid(
    token_bearer: str = Depends(oauth2_scheme),
    
    token_cookie: Union[str, None] = Cookie(default=None, alias="access_token"),
) -> str:
    if token_bearer:
        return token_bearer
    if token_cookie:
         return token_cookie
    raise HTTPException(
        status_code=401,
        detail="Non authentifié. Jeton d'accès manquant (Header ou Cookie).",
        headers={"WWW-Authenticate": "Bearer"},
    )

class UtilisateurService:
    def __init__(self):
        self.dao = utilisateur_dao


    def create_user(self, user_data: model_utilisateur.UtilisateurCreate) -> dict:
        if not user_data.nom or not user_data.email or not user_data.motDePasse:
            raise ValueError("Les champs nom, email et motDePasse sont obligatoires.")
        if self.dao.get_user_by_email(str(user_data.email)):
            raise ValueError(f"L’utilisateur avec l’email '{user_data.email}' existe déjà.")

        user = self.dao.insert_user(user_data)
        return model_utilisateur.convert_to_user_view(user)
    
    def get_user_by_id(self, user_id: int) -> model_utilisateur.UtilisateurBase:
        user_data = self.dao.get_user_by_id(user_id)
        if not user_data:
            raise ValueError(f"Aucun utilisateur trouvé avec l’ID {user_id}")
        return model_utilisateur.UtilisateurBase(**user_data)
    

    def list_users(self) -> List[model_utilisateur.UtilisateurBase]:
        users_data = self.dao.get_all_users()
        #return [model_utilisateur.UtilisateurBase(**u) for u in users_data]
        return [UserView(**u) for u in users_data]
    

    def delete_user(self, user_id: int) -> dict:
        existing_user = self.dao.get_user_by_id(user_id)
        if not existing_user:
            raise ValueError(f"Utilisateur {user_id} introuvable.")
        return self.dao.delete_user(user_id)
    

    # --- Auth ---
    def authenticate(self, email: str, motDePasse: str) -> model_utilisateur.Utilisateur:
        user = self.dao.get_user_by_email(email)
        if not user or not verify_password(motDePasse, user["motDePasse"]):
            raise HTTPException(status_code=401, detail="Email ou mot de passe invalide")
        if not user["actif"]:
            raise HTTPException(
                status_code=403, 
                detail="Accès refusé. Le compte est désactivé."
            )
        return model_utilisateur.Utilisateur(**user)

    
    def get_current_user(self, 
        token: str = Depends(get_current_token_combined)
    ) -> model_utilisateur.Utilisateur:
        
        token_decoded = validate_token(token)
        user = self.dao.get_user_by_email(token_decoded.sub)
        if not user:
            raise HTTPException(status_code=401, detail="Utilisateur introuvable")
        if not user["actif"]:
            raise HTTPException(
                status_code=403, 
                detail="Accès refusé. Le compte est désactivé."
            )
        return model_utilisateur.Utilisateur(**user)
    '''

    def get_current_user(self, token: str = Depends(get_current_token_hybrid)) -> model_utilisateur.Utilisateur:
        token_decoded = validate_token(token)
        user = self.dao.get_user_by_email(token_decoded.sub)
        if not user:
            raise HTTPException(status_code=401, detail="Utilisateur introuvable")
        if not user["actif"]:
            raise HTTPException(
                status_code=403, 
                detail="Accès refusé. Le compte est désactivé."
            )
        return model_utilisateur.Utilisateur(**user)
    '''
   
    def update_statut_user(self,user_id: int, actif:bool)-> model_utilisateur.UtilisateurBase:
        user_data = self.dao.update_user_statut(user_id,actif)
        if not user_data:
            raise ValueError(f"Erreur dans la mise a jour du statut")
        return model_utilisateur.UtilisateurBase(**user_data)
        
    
    def refresh_access_token(self, refresh_token: str) -> str:
        return refresh_access_token(refresh_token)
