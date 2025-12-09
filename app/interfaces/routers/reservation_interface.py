from fastapi import APIRouter, Depends, HTTPException
from app.services.models import model_utilisateur
from app.services.models.model_reservation import ReservationBase
from app.services.reservation_service import ReservationService
from app.services.utilisateur_service import UtilisateurService

router = APIRouter(prefix="/reservations", tags=["Réservations"])
service = ReservationService()
Userservice = UtilisateurService()

@router.get("/")
def get_reservations(
    current_user: model_utilisateur.Utilisateur = Depends(Userservice.get_current_user)):
    if current_user.role != "admin":
        raise HTTPException(
            status_code=403,
            detail="Seul un administrateur peut consulter la liste de toutes les réservations."
        )
    return service.list_reservations()

@router.get("/{id}")
def get_reservation(id: int):
    reservation = service.get_reservation_by_id(id)
    if not reservation:
        raise HTTPException(status_code=404, detail="Réservation introuvable")
    return reservation

@router.post("/",
            summary="Create a reservation (requires auth)")
def create_reservation(reservation: ReservationBase,
                       current_user: model_utilisateur.Utilisateur = Depends(Userservice.get_current_user)):
    try:
        reservation.id_utilisateur = current_user.id
        return service.create_reservation(reservation)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.delete("/{id}",
            summary="Delete reservation (requires auth)",
            dependencies=[Depends(Userservice.get_current_user)])
def delete_reservation(id: int):
    return service.delete_reservation(id)
