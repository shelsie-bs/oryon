from pydantic import BaseModel
from typing import Optional


class UtilisateurBase(BaseModel):
    nom: str
    prenom: str
    email: str
    motDePasse: str
    role: str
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