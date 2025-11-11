from app.services.reservation_service import ReservationService
from app.services.models.model_reservation import ReservationBase, ReservationArticle
from app.services.article_service import ArticleService
from datetime import date

service = ReservationService()
article_service = ArticleService()


def test_create_reservation():
    articles = article_service.list_articles()
    assert articles, "Aucun article trouvé dans la base pour créer une réservation."
    article = articles[0]
    reservation_data = ReservationBase(
        id_utilisateur=1,  
        date_reservation=date.today(),
        date_limite=date(2025, 12, 31),
        status="en_cours",
        articles=[ReservationArticle(id_article=article.id)],
    )

    response = service.create_reservation(reservation_data)

    assert "succès" in response["message"].lower()
    assert response["reservation_id"] is not None


def test_list_reservations():
    reservations = service.list_reservations()
    assert isinstance(reservations, list)
    if reservations:
        assert "id_utilisateur" in reservations[0]


def test_get_reservation_by_id():
    reservations = service.list_reservations()
    assert reservations, "Aucune réservation trouvée pour le test."
    first_reservation_id = reservations[-1]["id"]

    data = service.get_reservation_by_id(first_reservation_id)
    assert data["id"] == first_reservation_id


def test_delete_reservation():
    reservations = service.list_reservations()
    if not reservations:
        test_create_reservation()
        reservations = service.list_reservations()

    last_reservation = reservations[-1]
    response = service.delete_reservation(last_reservation["id"])

    assert "supprimée" in response["message"].lower()
