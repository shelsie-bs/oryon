from pydantic import BaseModel
from datetime import date
from typing import List, Optional


class ReservationArticle(BaseModel):
    id_article: int

    def __eq__(self, other):
        if not isinstance(other, ReservationArticle):
            return NotImplemented
        return self.id_article == other.id_article


class ReservationBase(BaseModel):
    id_utilisateur: int
    date_reservation: date
    date_limite: date
    status: Optional[str] = "en_attente"
    articles: List[ReservationArticle]

    def __eq__(self, other):
        if not isinstance(other, ReservationBase):
            return NotImplemented
        return (
            self.id_utilisateur == other.id_utilisateur
            and self.status == other.status
            and self.date_reservation == other.date_reservation
            and self.date_limite == other.date_limite
            and self.articles == other.articles
        )
    class Config:
        from_attributes = True


class Reservation(ReservationBase):
    id: int

    def __eq__(self, other):
        if not isinstance(other, Reservation):
            return NotImplemented
        return super().__eq__(other) and self.id == other.id
