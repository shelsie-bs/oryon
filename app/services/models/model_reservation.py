from pydantic import BaseModel, Field, field_validator
from datetime import date
from typing import List, Optional


class ReservationArticle(BaseModel):
    id_article: int = Field(..., gt=0)

    def __eq__(self, other):
        if not isinstance(other, ReservationArticle):
            return NotImplemented
        return self.id_article == other.id_article


class ReservationBase(BaseModel):
    id_utilisateur: int = Field(..., gt=0)
    date_reservation: date = Field(...)
    date_limite: date = Field(...)
    status: Optional[str] = "en_cours"
    articles: List[ReservationArticle] = Field(..., min_length=1)

    @field_validator("date_limite")
    def verifier_dates(cls, v, info):
        date_res = info.data.get("date_reservation")
        if date_res and v <= date_res:
            raise ValueError("La date limite doit être postérieure à la date de réservation.")
        return v

    @field_validator("articles")
    def verifier_articles(cls, v):
        if not v or len(v) == 0:
            raise ValueError("La réservation doit contenir au moins un article.")
        return v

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
