from app.accesAuxDonnes.dao.article_dao import (
    get_all_articles,
    get_article_by_id,
    insert_article,
    delete_article,
)

from app.services.models.model_article import ArticleBase


# --- Test d’insertion ---
def test_insert_article():
    article = ArticleBase(
        titre="Clé USB 64Go",
        description="Stockage rapide USB 3.0",
        categorie="Informatique",
        prix=15.99,
        id_utilisateur=5,
        disponible=True
    )

    result = insert_article(article)
    print(result)
    assert result["message"] == "Article ajouté avec succès"


# --- Test lecture ---
def test_get_articles():
    result = get_all_articles()
    print(result)
    assert isinstance(result, list)
    if len(result) > 0:
        assert "titre" in result[0]


# --- Test lecture par ID ---
def test_get_article_by_id():
    article = get_article_by_id(3)  # suppose que l'ID 1 existe
    print(article)
    assert article is not None


# --- Test suppression ---
def test_delete_article():
    result = delete_article(1)  # remplace 1 par un ID test
    print(result)
    assert "supprimé" in result["message"].lower()
