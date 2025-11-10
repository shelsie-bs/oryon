from pydantic import BaseModel, EmailStr
from typing import Optional


class UtilisateurBase(BaseModel):
    nom: str
    prenom: str
    email: EmailStr
    password: str
    role: str
    active: bool

    def __eq__(self, other):
        if not isinstance(other, UtilisateurBase):
            return NotImplemented
        return (
            self.nom == other.nom
            and self.email == other.email
            and self.password == other.password
            and self.role == other.role
            and self.active == other.active
        )


class Utilisateur(UtilisateurBase):
    id: int

    def __eq__(self, other):
        if not isinstance(other, Utilisateur):
            return NotImplemented
        return super().__eq__(other) and self.id == other.id