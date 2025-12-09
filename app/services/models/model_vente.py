from pydantic import BaseModel, Field
from datetime import date
from typing import List, Literal, Optional
from .model_article import ArticleBase


class LigneVente(BaseModel):
    id_article: int
    quantite: int = Field(..., gt=0)

    def calculer_prix_partiel(self, article: ArticleBase) -> float:
        return article.calculer_prix(self.quantite)


class VenteBase(BaseModel):
    id_utilisateur: int
    date_vente: date
    lignes: List[LigneVente]
    status: Literal["en_attente", "en_cours", "terminée"] = "en_attente"
    prixTotal: Optional[float] = None

    class Config:
        from_attributes = True

    def __eq__(self, other):
        if not isinstance(other, VenteBase):
            return NotImplemented
        return (
            self.id_utilisateur == other.id_utilisateur
            and self.date_vente == other.date_vente
            and self.lignes == other.lignes
            and self.status == other.status
            and abs((self.prixTotal or 0) - (other.prixTotal or 0)) < 1e-6
        )

    def calculer_prix_total(self, articles: List[ArticleBase]) -> float:
        total = 0.0
        for ligne in self.lignes:
            article = next((a for a in articles if a.id == ligne.id_article), None)
            if article:
                total += ligne.calculer_prix_partiel(article)
        self.prixTotal = total
        return total


class Vente(VenteBase):
    id: Optional[int]
    prix_total: Optional[float]
