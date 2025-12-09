import bcrypt
import requests
from fastapi import HTTPException
from starlette import status
from app.interfaces.model_view.model_view_token import TokenView
from app.interfaces.model_view.model_view_token_decode import TokenViewDecoded
from app.accesAuxDonnes.dao.utilisateur_dao import get_user_by_email
from app.config.env import settings
from app.services.models.model_token import TokenBase
from app.services.security import get_password_hash, verify_password
from app.services.token_service import TokenService
import datetime
import requests
from fastapi import HTTPException
from starlette import status
import jwt
from passlib.context import CryptContext


pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_token(token: str) -> str:
    return pwd_context.hash(token.encode('utf-8'))

def authenticate_and_issue_token(email: str, password: str) -> TokenView:
    user = get_user_by_email(email)
    if not user or not verify_password(password, user["motDePasse"]):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Email ou mot de passe incorrect",
        )

    # 🔥 Appel au service AUTH externe (c’est LUI qui crée les JWT)
    try:
        response = requests.post(settings.TOKEN_ENDPOINT, {"username": user["email"]})
    except Exception:
        raise HTTPException(status_code=500, detail="Erreur de communication avec Auth Service")

    if response.status_code != 200:
        raise HTTPException(
            status_code=500,
            detail="Impossible d’obtenir le token depuis Auth Service",
        )

    token_data = response.json()
    refresh_token_complet = token_data.get("refresh_token")

    # ➜ Si refresh existe, stockage hashé dans ta DB
    if refresh_token_complet:
        hashed_refresh = hash_token(refresh_token_complet)

        token_service = TokenService()
        new_token = TokenBase(
            refresh_token=hashed_refresh,
            id_utilisateur=user["id"],
            is_revoked=False
        )
        token_service.create_token(new_token)

    return TokenView(**token_data)

def validate_token(token: str) -> TokenViewDecoded:
    try:
        response = requests.post(settings.TOKEN_VALIDATE_ENDPOINT, {"token": token})
    except Exception:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)

    if response.status_code == status.HTTP_403_FORBIDDEN:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,
                            detail=response.json()["detail"])

    if response.status_code != status.HTTP_200_OK:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Impossible de valider le token depuis le service Auth",
        )

    token_data = response.json()
    return TokenViewDecoded(**token_data)

def refresh_access_token(refresh_token: str):
    token_service = TokenService()

    stored = token_service.find_by_refresh_token(refresh_token)
    if stored is None or stored["is_revoked"]:
        raise HTTPException(401, "Refresh token invalide ou déjà utilisé")

    user_id = stored["id"]
    try:
        response = requests.post(
            settings.TOKEN_REFRESH_ENDPOINT,
            json={"refresh_token": refresh_token}
        )
    except:
        raise HTTPException(500, "Service Auth inaccessible")

    if response.status_code != 200:
        raise HTTPException(response.status_code, "Erreur Auth Service")

    data = response.json()
    new_access = data["access_token"]  # uniquement l'access token

    # --- Révocation du refresh token utilisé ---
    token_service.revoke_refresh_token(stored["id"])

    return new_access


"""
def authenticate_and_issue_token(email: str, password: str) -> TokenView:
    user = get_user_by_email(email)
    if not user or not verify_password(password, user["motDePasse"]):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Email ou mot de passe incorrect",
            headers={"WWW-Authenticate": "Bearer"},
        )

    try:
        response = requests.post(settings.TOKEN_ENDPOINT, {"username": user["email"]})
    except Exception:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)

    if response.status_code != status.HTTP_200_OK:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Impossible d’obtenir le token depuis le service Auth",
        )

    token_data = response.json()
    refresh_token_to_store = token_data.get("refresh_token")
    return TokenView(**token_data)

def validate_token(token: str) -> TokenViewDecoded:
    try:
        response = requests.post(settings.TOKEN_VALIDATE_ENDPOINT, {"token": token})
    except Exception:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)

    if response.status_code == status.HTTP_403_FORBIDDEN:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,
                            detail=response.json()["detail"])

    if response.status_code != status.HTTP_200_OK:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Impossible de valider le token depuis le service Auth",
        )

    token_data = response.json()
    return TokenViewDecoded(**token_data)

def refresh_access_token(refresh_token: str) -> str:
    try:
        response = requests.post(
            settings.TOKEN_REFRESH_ENDPOINT,
            json={"refresh_token": refresh_token}
        )
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Impossible de contacter le service Auth"
        )

    if response.status_code != 200:
        raise HTTPException(
            status_code=response.status_code,
            detail=response.json().get("detail", "Erreur de rafraîchissement")
        )

    return response.json()["access_token"]

"""