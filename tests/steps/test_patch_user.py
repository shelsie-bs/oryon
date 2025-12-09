import requests
from pytest_bdd import scenarios, given, when, then, parsers

#lien vers le mock
BASE_URL = "https://caa3fd0c-6fb4-440a-a0c3-584a34f21fef.mock.pstmn.io"

scenarios("../features/patch_user.feature")

@given("le mock server Oryon est en ligne")
def mock_is_up():
    r = requests.get(BASE_URL)
    assert r.status_code in [200, 404]

@given(parsers.parse("l'utilisateur avec l'id {user_id:d} existe"))
def check_existing_user(user_id):
    resp = requests.get(f"{BASE_URL}/users/{user_id}")
    assert resp.status_code == 200
    return resp

@when(parsers.parse("Je modifie le statut du compte de l'utilisateur {user_id:d}"))
def update_status(request):
    statut = {"active": "false"}
    resp = requests.patch(f"{BASE_URL}/users/", json=statut)
    request._post_reservation_response = resp
    return resp

@then(parsers.parse("le code de la réponse doit être {code:d}"))
def check_status_code(request, code):
    resp = request._post_reservation_response
    assert resp.status_code == code

@then(parsers.parse("la réponse doit inclure l'utilisateur {user_id:d} avec son statut modifié"))
def check_user_fields(request):
    resp = request._post_reservation_response
    data = resp.json()
    assert data["active"] == "false"

