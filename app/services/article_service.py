from typing import List, Optional
from app.accesAuxDonnes.dao.article_dao import (
    get_all_articles,
    get_article_by_category,
    get_article_by_id,
    get_article_by_title,
    insert_article,
    delete_article,
    get_stock,
    update_stock
)
from app.services.models.model_article import ArticleBase


class ArticleService:
    def list_articles(self) -> List[ArticleBase]:
        articles_data = get_all_articles()
        return [ArticleBase(**a) for a in articles_data]

    def get_article(self, article_id: int) -> Optional[ArticleBase]:
        """
        Récupère un article par son ID.
        """
        article_data = get_article_by_id(article_id)
        if not article_data:
            return None
        return ArticleBase(**article_data)

    def create_article(self, article: ArticleBase):
        if article.prix < 0:
            raise ValueError("Le prix d’un article ne peut pas être négatif.")
        
        # Appel DAO
        return insert_article(article)

    def remove_article(self, article_id: int):
        return delete_article(article_id)

    def get_stock_article(self, article_id: int) -> Optional[int]:
        return get_stock(article_id)

    def update_stock_article(self, article_id: int, quantite: int):
        if quantite == 0:
            raise ValueError("La quantité de mise à jour ne peut pas être 0.")
        return update_stock(article_id, quantite)

    
    def calculer_prix_total(self, article_id: int, quantite: int) -> float:
        article = self.get_article(article_id)
        if not article:
            raise ValueError(f"Article {article_id} introuvable.")
        return article.prix * quantite

    def get_article_by_titre(self, article_titre) -> Optional[ArticleBase]:
        article_data = get_article_by_title(article_titre)
        if not article_data:
            return None
        return ArticleBase(**article_data)

    def get_article_by_categorie(self, article_categorie) -> List[ArticleBase]:
        articles_data = get_article_by_category(article_categorie)
        if not articles_data:
            return []
        return [ArticleBase(**a) for a in articles_data]
