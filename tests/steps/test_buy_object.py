import requests
from pytest_bdd import given, when, then, scenario
import pytest

BASE_URL = "https://caa3fd0c-6fb4-440a-a0c3-584a34f21fef.mock.pstmn.io"

@scenario("../features/buy_object.feature", "Achat réussi d’un objet disponible")
def test_buy_object():
    pass


@given("le mock server Oryon est en ligne")
def mock_is_up():
    r = requests.get(BASE_URL)
    assert r.status_code in [200, 404]


@pytest.fixture
@when("j’achète l’objet avec l’identifiant 6")
def buy_object():
    payload = {
        "acheteur_id": 3,
        "vendeur_id": 5,
        "article_id": 6,
        "quantite": 1,
        "prixTotal": 450,
        "dateVente": "2025-09-20T16:30:00",
        "status": "PAYEE"
    }
    r = requests.post(f"{BASE_URL}/vente", json=payload)
    
    assert r.status_code in [200, 201]
    return r.json()


@then('la réponse doit confirmer la transaction avec le status "PAYEE"')
def check_transaction_status(buy_object):
    transaction = buy_object
    assert "status" in transaction
    assert transaction["status"] == "PAYEE"
    assert transaction["acheteur_id"] == 3
    assert transaction["vendeur_id"] == 5
    assert transaction["article_id"] == 6
    assert transaction["quantite"] == 1
    assert transaction["prixTotal"] == 450