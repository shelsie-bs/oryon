from typing import Optional
from pydantic import BaseModel

class ArticleBase(BaseModel):
    id: Optional[int] = None
    titre: str
    description: str
    categorie: str
    prix: float
    id_utilisateur: int
    disponible: bool

    def __eq__(self, other):
        if not isinstance(other, ArticleBase):
            return NotImplemented
        return (
            self.id == other.id
            and self.titre == other.titre
            and self.description == other.description
            and self.categorie == other.categorie
            and self.disponible == other.disponible
            and abs(self.prix - other.prix) < 1e-6
            and self.id_utilisateur == other.id_utilisateur
        )
    
class Article(ArticleBase):
    id: int

    def __eq__(self, other):
        if not isinstance(other, Article):
            return NotImplemented
        
        return super().__eq__(other) and self.id == other.id
    
def calculer_prix(self, quantite: int) -> float:
        return self.prix * quantite