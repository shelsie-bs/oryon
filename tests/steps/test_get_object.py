import pytest
import requests
from pytest_bdd import scenarios, given, when, then, parsers

BASE_URL = "https://caa3fd0c-6fb4-440a-a0c3-584a34f21fef.mock.pstmn.io"

scenarios("../features/get_object.feature")


@given(parsers.parse("le mock server Oryon est en ligne"))
@given("le mock server Oryon est en ligne")
def mock_is_up():
    r = requests.get(BASE_URL)
    assert r.status_code in [200, 404]


@when(parsers.parse('Je fais une recherche par titre "{titre}"'))
def search_object(request):
    titre = "Livre - Introduction à Java"
    resp = requests.get(f"{BASE_URL}/articles?titre={titre}")
    request._get_object_response = resp
    return resp

@then(parsers.parse("la réponse status code doit être {code:d}"))
def check_status_code(request, code):
    resp = request._get_object_response
    assert resp.status_code == code
    
@then(parsers.parse('la réponse doit inclure un objet avec le titre "{titre}"'))
def check_object_fields(request, titre):
    resp = request._get_object_response
    data = resp.json()
    assert data["titre"] == titre

@when(parsers.parse('Je fais une recherche par titre "{titre}"'))
def search_object(request):
    titre = "Livre - Introduction à Kotlin"
    resp = requests.get(f"{BASE_URL}/articles?titre={titre}")
    request._get_object_response = resp
    return resp

@then(parsers.parse("la réponse status code doit être {code:d}"))
def check_status_code(request, code):
    resp = request._get_object_response
    assert resp.status_code == code

@then(parsers.parse('la réponse doit inclure un message "{message}"'))
def check_object_fields(request, message):
    resp = request._get_object_response
    data = resp.json()
    assert data["message"] == message


