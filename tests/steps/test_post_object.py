import requests
from pytest_bdd import given, when, then, scenario
import pytest

# Remplace ici par ton URL Postman Mock Server
BASE_URL = "https://caa3fd0c-6fb4-440a-a0c3-584a34f21fef.mock.pstmn.io"

@scenario("../features/post_object.feature", "Création d’un nouvel objet via l’API Mock")
def test_create_object():
    pass


@given("le mock server Oryon est en ligne")
def mock_is_up():
    # On teste une requête simple pour s'assurer que le mock répond
    r = requests.get(BASE_URL)
    assert r.status_code in [200, 404]  # 404 possible si endpoint inexistant

@pytest.fixture
@when('je crée un nouvel objet avec le titre "Ordinateur portable Dell Inspiron 15"')
def create_object():
    payload = {
       "titre": "Ordinateur portable Dell Inspiron 15",
        "description": "PC portable avec processeur i5, 8 Go RAM, 256 Go SSD. Parfait pour les cours et projets.",
        "prix": 450,
        "categorie": "Électronique",
        "vendeur_id": 5
    }
    r = requests.post(f"{BASE_URL}/article", json=payload)
    assert r.status_code in [200, 201]
    return r.json()


@then("la réponse doit contenir l'objet créé avec un id")
def check_created_object(create_object):
    assert "id" in create_object
    assert create_object["titre"] == "Ordinateur portable Dell Inspiron 15"
    assert create_object["description"].startswith("PC portable")
    assert create_object["prix"] == 450
    assert create_object["categorie"] == "Électronique"
    assert create_object["vendeur_id"] == 5
