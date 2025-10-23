import pytest
import requests
from pytest_bdd import scenarios, given, when, then, parsers

BASE_URL = "https://caa3fd0c-6fb4-440a-a0c3-584a34f21fef.mock.pstmn.io"

scenarios("../features/post_reservation.feature")


@given(parsers.parse("Je suis connecté"))
def check_connection():
    user = {"email": "alice.dupont@univ.ca", "password": "pass123"}
    resp = requests.post(f"{BASE_URL}/users/Login", json=user)
    assert resp.status_code == 200
    return resp

@when(parsers.parse("Je fais une nouvelle réservation"))
def create_reservation(request):
    reservation = {       
        "id": 6,
        "user_id": 4,
        "article_id": 6,
        "dateReservation": "2025-09-20T15:00:00",
        "status": "CONFIRMEE"
    }
    resp = requests.post(f"{BASE_URL}/reservation", json= reservation)
    request._post_reservation_response = resp
    return resp


@then(parsers.parse("le code de la réponse doit être {code:d}"))
def check_status_code(request, code):
    resp = request._post_reservation_response
    assert resp.status_code == code

@then(parsers.parse("la réponse doit inclure une nouvelle réservation pour l'utilisateur de l'id {user_id:d}"))
def check_reservation_fields(request, user_id):
    resp = request._post_reservation_response
    data = resp.json()
    assert data["user_id"] == user_id
    assert data["status"] == "CONFIRMEE"
    assert data["article_id"] == 6


@given("Je ne suis pas connecté")
def not_logged_in():
    pass

@when(parsers.parse("Je fais une nouvelle réservation alors que je ne suis pas connecté"))
def create_reservation_not_login(request):
    resp = requests.post(f"{BASE_URL}/reservation")
    request._post_reservation_response = resp
    return resp.json()


@then(parsers.parse("la réponse status code doit être {code:d}"))
def check_status_code_failed(request, code):
    resp = request._post_reservation_response
    assert resp.status_code == code

@then(parsers.parse('la réponse doit inclure un message d\'erreur "{Error}"'))
def check_reservation_faild_fields(request, Error):
    resp = request._post_reservation_response
    data = resp.json()
    assert data["Error"] == Error