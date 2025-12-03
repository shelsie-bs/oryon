from fastapi import APIRouter, Depends, HTTPException
from app.services.models import model_utilisateur
from app.services.models.model_article import ArticleBase
from app.services.article_service import ArticleService
from starlette import status

from app.services.utilisateur_service import UtilisateurService

router = APIRouter(prefix="/articles", tags=["Articles"])
service = ArticleService()
userservice = UtilisateurService()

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


@router.post("/",
    summary="create article (requires auth)")
def create_article(
    article: ArticleBase,
    current_user: model_utilisateur.Utilisateur = Depends(userservice.get_current_user)
):
    try:
        article.id_utilisateur = current_user.id
        return service.create_article(article)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
    



@router.delete("/{id}",
            summary="delete article (requires auth)",
            dependencies=[Depends(userservice.get_current_user)])
def delete_article(id: int):
    return service.remove_article(id)
