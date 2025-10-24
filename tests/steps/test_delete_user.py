import pytest
import requests
from pytest_bdd import scenarios, given, when, then, parsers

BASE_URL = "https://caa3fd0c-6fb4-440a-a0c3-584a34f21fef.mock.pstmn.io"

scenarios("../features/delete_user.feature")

@given("le mock server Oryon est en ligne")
def mock_is_up():
    r = requests.get(BASE_URL)
    assert r.status_code in [200, 404]

@given(parsers.parse("l'utilisateur avec l'id {user_id:d} existe"))
def check_existing_user2(user_id):
    resp = requests.get(f"{BASE_URL}/users?id={user_id}")
    assert resp.status_code == 200
    return resp

@when(parsers.parse("Je supprime le compte de l'utilisateur {user_id:d}"))
def delete_account(request):
    user_id = 2
    resp = requests.delete(f"{BASE_URL}/user?id={user_id}")
    request._post_reservation_response = resp
    return resp


@then(parsers.parse("le code de la réponse doit être {code:d}"))
def check_status_code(request, code):
    resp = request._post_reservation_response
    assert resp.status_code == code

@then(parsers.parse('la réponse doit inclure le message "{message}"'))
def check_message(request, message):
    resp = request._post_reservation_response
    data = resp.json()
    assert data["message"] == message