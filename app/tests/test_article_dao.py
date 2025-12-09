from app.accesAuxDonnes.dao.article_dao import (
    get_all_articles,
    get_article_by_id,
    insert_article,
    delete_article,
)
from app.services.models.model_article import ArticleBase


def test_insert_article():
    article = ArticleBase(
        titre="Test DAO USB",
        description="Stockage rapide USB",
        categorie="Informatique",
        prix=10.50,
        disponible=True,
        id_utilisateur=1
    )

    result = insert_article(article)
    assert isinstance(result, dict)
    assert "succès" in result["message"].lower()


def test_get_articles():
    articles = get_all_articles()
    assert isinstance(articles, list)
    if len(articles) > 0:
        assert "titre" in articles[0]


def test_get_article_by_id():
    # On vérifie seulement que la fonction ne crash pas
    article = get_article_by_id(1)  # un ID réel si possible
    assert article is None or isinstance(article, dict)


def test_delete_article():
    # Supprime un ID qui existe ou non : DAO renvoie toujours un message
    result = delete_article(99999)
    assert isinstance(result, dict)
    assert "supprimé" in result["message"].lower()
