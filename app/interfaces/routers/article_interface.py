from fastapi import APIRouter, HTTPException
from app.services.models.model_article import ArticleBase
from app.services.article_service import ArticleService

router = APIRouter(prefix="/articles", tags=["Articles"])
service = ArticleService()

@router.get("/")
def get_articles():
    return service.get_all_articles()

@router.get("/{id}")
def get_article(id: int):
    article = service.get_article_by_id(id)
    if not article:
        raise HTTPException(status_code=404, detail="Article introuvable")
    return article

@router.post("/")
def create_article(article: ArticleBase):
    try:
        return service.create_article(article)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.delete("/{id}")
def delete_article(id: int):
    return service.delete_article(id)
