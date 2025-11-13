from fastapi import APIRouter, HTTPException
from starlette import status
from starlette.responses import JSONResponse

from app.interface.model_view.view_article import ArticleView
from app.services.article_service import ArticleService
from app.services.models.model_article import ArticleBase


router = APIRouter(prefix="/articles", tags=["articles"])

service = ArticleService()

@router.get("/", response_model=list[ArticleView])
def get_stations():
    return service.list_articles()

@router.get("/titre/{article_titre}", response_model=ArticleBase)
def get_article_by_title(article_titre: str):
    article = service.get_article_by_titre(article_titre)
    if not article:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Article introuvable")
    return article

@router.get("/categorie/{article_categorie}", response_model=list[ArticleBase])
def get_article_by_category_route(article_categorie: str):
    articles = service.get_article_by_categorie(article_categorie)
    if not articles:
        raise HTTPException(status_code=404, detail="Aucun article trouvé pour cette catégorie")
    return articles

