from fastapi import APIRouter, HTTPException
from app.services.models.model_article import ArticleBase
from app.services.article_service import ArticleService
from starlette import status

router = APIRouter(prefix="/articles", tags=["Articles"])
service = ArticleService()

@router.get("/")
def get_articles():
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


@router.post("/")
def create_article(article: ArticleBase):
    try:
        return service.create_article(article)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.delete("/{id}")
def delete_article(id: int):
    return service.remove_article(id)
