import pytest
from pydantic import ValidationError
from app.services.models import model_utilisateur


def test_utilisateur_valide():
    user = model_utilisateur.UtilisateurBase(
        nom="Dupont",
        prenom="Jean",
        email="jean.dupont@example.com",
        motDePasse="secret123",
        role="admin",
        actif=True
    )
    assert user.nom == "Dupont"
    assert user.email == "jean.dupont@example.com"
    assert user.actif is True


def test_utilisateur_non_valide():
    with pytest.raises(ValidationError) as exc_info:
        model_utilisateur.UtilisateurBase(
            nom="A",                     
            prenom="",                    
            email="not-an-email",         
            motDePasse="123",             
            role="a",                     
            actif="true"                   
        )
    errors = exc_info.value.errors()

    # Vérifie que les champs invalides sont bien dans les erreurs
    field_names = [error["loc"][0] if error["loc"] else None for error in errors]
    assert "nom" in field_names
    assert "prenom" in field_names
    assert "email" in field_names
    assert "motDePasse" in field_names
    assert "role" in field_names
