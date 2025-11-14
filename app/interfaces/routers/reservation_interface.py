from fastapi import APIRouter, HTTPException
from app.services.models.model_reservation import ReservationBase
from app.services.reservation_service import ReservationService

router = APIRouter(prefix="/reservations", tags=["Réservations"])
service = ReservationService()

@router.get("/")
def get_reservations():
    return service.get_all_reservations()

@router.get("/{id}")
def get_reservation(id: int):
    reservation = service.get_reservation_by_id(id)
    if not reservation:
        raise HTTPException(status_code=404, detail="Réservation introuvable")
    return reservation

@router.post("/")
def create_reservation(reservation: ReservationBase):
    try:
        return service.create_reservation(reservation)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.delete("/{id}")
def delete_reservation(id: int):
    return service.delete_reservation(id)
