from pydantic import BaseModel

from app.services.models.model_article_base import ArticleBase

class Article(ArticleBase):
    id: int

    def __eq__(self, other):
        if not isinstance(other, Article):
            return NotImplemented
        
        return super().__eq__(other) and self.id == other.id
    
def calculer_prix(self, quantite: int) -> float:
        return self.prix * quantite