# app/tests/test_service/test_utilisateur_service.py
import uuid
import pytest
from app.services.utilisateur_service import UtilisateurService
from app.services.models import model_utilisateur

service = UtilisateurService()


@pytest.fixture
def utilisateur_temporaire():
    """Fixture pour créer un utilisateur avant un test et le supprimer ensuite."""
    user_data = model_utilisateur.UtilisateurBase(
        nom="Test",
        prenom="User",
        email="testuser4@example.com",
        motDePasse="123456",
        password="123456",
        role="admin",
        actif=True
    )
    created = service.create_user(user_data)
    yield created
    try:
        if created and "id" in created:
            service.delete_user(created["id"])
    except Exception:
        pass


def test_create_user():
    """Teste la création d’un utilisateur valide"""
    user_data = model_utilisateur.UtilisateurBase(
        nom="Jean",
        prenom="Dupont",
        email = f"jean_{uuid.uuid4().hex[:4]}@example.com",
        motDePasse="motdepasse",
        password="motdepasse",
        role="acheteur",
        actif=True
    )

    result = service.create_user(user_data)
    assert "id" in result or "message" in result


def test_get_user_by_id(utilisateur_temporaire):
    """Teste la récupération d’un utilisateur par ID"""
    user_id = utilisateur_temporaire.get("id")
    user = service.get_user_by_id(user_id)
    assert user.email == "testuser4@example.com"


def test_list_users():
    """Teste la récupération de la liste d'utilisateurs"""
    users = service.list_users()
    assert isinstance(users, list)
    if users:
        assert hasattr(users[0], "email")


def test_delete_user(utilisateur_temporaire):
    """Teste la suppression d’un utilisateur"""
    user_id = utilisateur_temporaire.get("id")
    result = service.delete_user(user_id)
    assert "message" in result or result is not None


def test_authenticate(utilisateur_temporaire):
    """Teste l’authentification d’un utilisateur existant"""
    user = service.authenticate("testuser4@example.com", "123456")
    assert user.email == "testuser4@example.com"



