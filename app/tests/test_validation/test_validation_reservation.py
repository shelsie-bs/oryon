import pytest
from datetime import date, timedelta
from pydantic import ValidationError
from app.services.models import model_reservation


def test_reservation_valide():
    reservation = model_reservation.ReservationBase(
        id_utilisateur=1,
        date_reservation=date.today(),
        date_limite=date.today() + timedelta(days=5),
        articles=[model_reservation.ReservationArticle(id_article=10)]
    )
    assert reservation.id_utilisateur == 1
    assert reservation.articles[0].id_article == 10
    assert reservation.status == "en_cours"


def test_reservation_non_valide():
    with pytest.raises(ValidationError) as exc_info:
        model_reservation.ReservationBase(
            id_utilisateur=0,
            date_reservation=date.today(),
            date_limite=date.today() - timedelta(days=1), 
            articles=[]  
        )
    errors = exc_info.value.errors()

    assert any(error["loc"] == ("id_utilisateur",) for error in errors)
    assert any(error["loc"] == ("date_limite",) for error in errors)
    assert any(error["loc"] == ("articles",) for error in errors)
