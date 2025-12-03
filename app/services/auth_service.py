import bcrypt
import requests
from fastapi import HTTPException
from starlette import status
from app.interfaces.model_view.model_view_token import TokenView
from app.interfaces.model_view.model_view_token_decode import TokenViewDecoded
from app.accesAuxDonnes.dao.utilisateur_dao import get_user_by_email
from app.config.env import settings
from app.services.security import get_password_hash, verify_password

# --- Authentification et génération de token ---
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

