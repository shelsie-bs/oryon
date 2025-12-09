import requests
from pytest_bdd import given, when, then, scenario
import pytest

BASE_URL = "https://caa3fd0c-6fb4-440a-a0c3-584a34f21fef.mock.pstmn.io"

@scenario("../features/delete_object.feature", "Suppression réussie d’un objet inapproprié")
def test_delete_object():
    pass


@given("le mock server Oryon est en ligne")
def mock_is_up():
    """Vérifie que le mock server est accessible."""
    r = requests.get(BASE_URL)
    assert r.status_code in [200, 404]


@pytest.fixture
@when("je supprime l’objet avec l’identifiant 6")
def delete_object():
    r = requests.delete(f"{BASE_URL}/article?id=6")
    assert r.status_code in [200]
    return r


@then("la réponse doit confirmer la suppression avec le code 200")
def check_delete_response(delete_object):
    assert delete_object.status_code in [200], "Le code de réponse doit être 200"
