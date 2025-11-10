from app.services.models.model_reservation import ReservationBase, ReservationArticle
from app.accèsAuxDonnes.dao import reservation_dao

def get_all_reservations_service():
    reservations_data = reservation_dao.get_all_reservations()
    reservations = []
    for r in reservations_data:
        articles = reservation_dao.get_articles_by_reservation_id(r["id"])
        r["articles"] = [ReservationArticle(id_article=a["id_article"]) for a in articles]
        reservations.append(ReservationBase(**r))
    return reservations


def get_reservation_by_id_service(reservation_id: int):
    data = reservation_dao.get_reservation_by_id(reservation_id)
    if not data:
        return None
    articles = reservation_dao.get_articles_by_reservation_id(reservation_id)
    data["articles"] = [ReservationArticle(id_article=a["id_article"]) for a in articles]
    return ReservationBase(**data)


def create_reservation_service(reservation: ReservationBase):
    return reservation_dao.insert_reservation(reservation)


def delete_reservation_service(reservation_id: int):
    return reservation_dao.delete_reservation(reservation_id)
