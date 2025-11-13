from typing import Optional
from pydantic import BaseModel, ValidationError, Field

class ArticleBase(BaseModel):
    id: Optional[int] = None
    titre: str = Field(..., min_length=2, max_length=100, description="Titre de l'article")
    description: str = Field(..., min_length=2, description="Description complète de l'article")
    categorie: str
    prix: float = Field(..., gt=0, description="Le prix doit être positif")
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
            and round(self.prix, 2) == round(other.prix, 2)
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