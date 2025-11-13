from app.services.models.model_article import ArticleBase


class ArticleView(ArticleBase):
    titre: str
    description: str
    categorie: str
    prix: float
    disponible: bool

def __eq__(self, other):
        if not isinstance(other, ArticleView):
            return NotImplemented
        return (
            self.titre == other.titre
            and self.description == other.description
            and self.categorie == other.categorie
            and round(self.prix, 2) == round(other.prix, 2)
            and self.disponible == other.disponible
        )