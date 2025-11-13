from pydantic import BaseModel, EmailStr, Field
from typing import Literal, Optional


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