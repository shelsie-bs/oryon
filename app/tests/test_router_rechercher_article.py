from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_get_all_articles():
    response = client.get("/articles/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_article_by_title():
    titre = "Test Article"

    response = client.get(f"/articles/titre/{titre}")
    if response.status_code == 404:
        assert response.status_code == 404
        assert response.json()["detail"] == "Article introuvable"
    else:
        assert response.status_code == 200
        data = response.json()
        assert data["titre"] == titre


def test_get_article_by_category():
    categorie = "Electronique"

    response = client.get(f"/articles/categorie/{categorie}")
    if response.status_code == 404:
        assert response.json()["detail"] == "Aucun article trouvé pour cette catégorie"
    else:
        assert response.status_code == 200
        assert isinstance(response.json(), list)
