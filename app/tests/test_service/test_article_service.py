import pytest
from app.services.article_service import ArticleService
from app.services.models.model_article import ArticleBase

service = ArticleService()

def test_create_article():
    article = ArticleBase(
        titre="Cahier A4 96 pages",
        description="Cahier ligné, format A4, couverture souple.",
        categorie="Papeterie",
        prix=2.50,
        disponible=True,
        id_utilisateur=1  
    )
    result = service.create_article(article)
    assert result["message"] == "Article ajouté avec succès"

def test_list_articles():
    articles = service.list_articles()
    assert isinstance(articles, list)
    assert len(articles) > 0
    assert hasattr(articles[0], "titre")
    assert hasattr(articles[0], "prix")

def test_get_article_by_id():
    articles = service.list_articles()
    last_article = articles[-1]
    article = service.get_article(last_article.id)
    assert article is not None
    assert article.titre == last_article.titre


def test_update_stock_article_increase():
    articles = service.list_articles()
    article = articles[0]
    old_stock = service.get_stock_article(article.id)
    new_stock_response = service.update_stock_article(article.id, +5)
    assert "Stock mis à jour" in new_stock_response["message"]
    updated_stock = service.get_stock_article(article.id)
    assert updated_stock == old_stock + 5



def test_delete_article():
    
    article = ArticleBase(
        titre="Stylo Bleu",
        description="Stylo bille à encre bleue, écriture fluide.",
        categorie="Papeterie",
        prix=1.20,
        disponible=True,
        stock=100,
        id_utilisateur=1 
    )
    created = service.create_article(article)
    assert "id" in created or "message" in created

    # Récupérons le dernier article
    articles = service.list_articles()
    last_article = articles[-1]

    # Supprimons-le
    result = service.remove_article(last_article.id)
    assert "supprimé" in result["message"].lower()
