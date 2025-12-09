import re
from pydantic import BaseModel, EmailStr, Field, SecretStr, field_validator
from typing import Literal, Optional

from app.interfaces.model_view.model_view_user import UserView


class UtilisateurBase(BaseModel):
    nom: str = Field(..., min_length=2, max_length=50)
    prenom: str = Field(..., min_length=2, max_length=50)
    email: EmailStr
    motDePasse: str = Field(..., min_length=6)
    role: Literal["acheteur", "vendeur", "admin"]
    actif: bool

    def __eq__(self, other):
        if not isinstance(other, UtilisateurBase):
            return NotImplemented
        return (
            self.nom == other.nom
            and self.email == other.email
            and self.motDePasse == other.motDePasse
            and self.role == other.role
            and self.actif == other.actif
        )


class Utilisateur(UtilisateurBase):
    id: int

    def __eq__(self, other):
        if not isinstance(other, Utilisateur):
            return NotImplemented
        return super().__eq__(other) and self.id == other.id
    
def convert_to_user_view(user: Utilisateur) -> UserView:
    return UserView(
        id=user.id,
        nom=user.nom,
        prenom=user.prenom,
        email=user.email,
        role=user.role
    )


class UtilisateurCreate(BaseModel):
    nom: str = Field(..., min_length=2, max_length=50)
    prenom: str = Field(..., min_length=2, max_length=50)
    email: EmailStr
    motDePasse: SecretStr  
    role: Literal["acheteur", "vendeur", "admin"]
    actif: bool

    @field_validator("motDePasse")
    def validate_password(cls, v: SecretStr) -> SecretStr:
        s = v.get_secret_value()
        if len(s) < 8:
            raise ValueError("Le mot de passe doit contenir au moins 8 caractères.")
        if not re.search(r"[A-Z]", s):
            raise ValueError("Le mot de passe doit contenir une majuscule.")
        if not re.search(r"[a-z]", s):
            raise ValueError("Le mot de passe doit contenir une minuscule.")
        if not re.search(r"[0-9]", s):
            raise ValueError("Le mot de passe doit contenir un chiffre.")
        if not re.search(r"[^A-Za-z0-9]", s):
            raise ValueError("Le mot de passe doit contenir un caractère spécial.")
        return v