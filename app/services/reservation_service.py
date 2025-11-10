from app.services.models.model_reservation import ReservationBase, ReservationArticle
from app.accèsAuxDonnes.dao import reservation_dao

from datetime import date
from typing import List
from accèsAuxDonnes.dao import reservation_dao, article_dao
from models.model_reservation import ReservationBase, ReservationArticle


class ReservationService:
    def __init__(self):
        self.reservation_dao = reservation_dao
        self.article_dao = article_dao

    def create_reservation(self, reservation_data: ReservationBase):
        for article_link in reservation_data.articles:
            article = self.article_dao.get_article_by_id(article_link.id_article)
            if not article:
                raise ValueError(f"Article ID {article_link.id_article} non trouvé.")

            if not article.get("disponible", True):
                raise ValueError(f"L'article {article['titre']} n'est pas disponible pour réservation.")

        reservation_data.date_reservation = reservation_data.date_reservation or date.today()

        inserted = self.reservation_dao.insert_reservation(reservation_data)
        return {
            "message": "Réservation créée avec succès",
            "reservation_id": inserted.get("id", None),
        }
    
    def get_reservation_by_id(self, reservation_id: int):
        data = self.reservation_dao.get_reservation_by_id(reservation_id)
        if not data:
            raise ValueError(f"Aucune réservation trouvée avec l'ID {reservation_id}.")
        return data

    def list_reservations(self) -> List[ReservationBase]:
        reservations = self.reservation_dao.get_all_reservations()
        if not reservations:
            return []
        return reservations

    def delete_reservation(self, reservation_id: int):
        reservation = self.reservation_dao.get_reservation_by_id(reservation_id)
        if not reservation:
            raise ValueError(f"Aucune réservation trouvée avec l'ID {reservation_id}.")
        return self.reservation_dao.delete_reservation(reservation_id)
