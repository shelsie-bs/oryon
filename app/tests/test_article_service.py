from app.services.article_service import ArticleService
from app.services.models.model_article import ArticleBase

service = ArticleService()

def test_create_article():
    article = ArticleBase(
        vendeur_id=1,
        titre="Test Article",
        description="Ceci est un test",
        prix=10.5,
        categorie="Test",
        disponible=True,
    )
    result = service.create_article(article)
    assert "message" in result
    assert result["message"] == "Article ajouté avec succès"
