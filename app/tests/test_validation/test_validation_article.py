import pytest
from pydantic import ValidationError
from app.services.models import model_article 


def test_article_valide():
    data = {
        "titre": "Chaise",
        "description": "Chaise confortable pour le bureau",
        "categorie": "Mobilier",
        "prix": 120.0,
        "id_utilisateur": 1,
        "disponible": True
    }
    article = model_article.ArticleBase(**data)
    assert article.titre == data["titre"]
    assert article.description == data["description"]
    assert article.categorie == data["categorie"]
    assert article.prix == data["prix"]
    assert article.id_utilisateur == data["id_utilisateur"]
    assert article.disponible == data["disponible"]


def test_article_non_valide():
    with pytest.raises(ValidationError) as exc_info:
        model_article.ArticleBase(
            titre="A",  
            description="", 
            categorie="Electronique",
            prix=-50.0,  
            id_utilisateur="abc",  
            disponible="true" 
        )
    errors = exc_info.value.errors()
    
    assert any(error["loc"] == ("titre",) for error in errors)
    assert any(error["loc"] == ("description",) for error in errors)
    assert any(error["loc"] == ("prix",) for error in errors)
    assert any(error["loc"] == ("id_utilisateur",) for error in errors)

