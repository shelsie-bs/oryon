
from typing import List
from app.services.models import model_utilisateur
from app.accesAuxDonnes.dao import utilisateur_dao


class UtilisateurService:
    def __init__(self):
        self.dao = utilisateur_dao

    def create_user(self, user_data: model_utilisateur.UtilisateurBase) -> dict:
        if not user_data.nom or not user_data.email or not user_data.motDePasse:
            raise ValueError("Les champs nom, email et motDePasse sont obligatoires.")

        existing_user = next(
            (u for u in self.dao.get_all_users() if u["email"] == user_data.email),
            None
        )
        if existing_user:
            raise ValueError(f"L’utilisateur avec l’email '{user_data.email}' existe déjà.")

        return self.dao.insert_user(user_data)
    

    def get_user_by_id(self, user_id: int) -> model_utilisateur.UtilisateurBase:
        user_data = self.dao.get_user_by_id(user_id)
        if not user_data:
            raise ValueError(f"Aucun utilisateur trouvé avec l’ID {user_id}")
        return model_utilisateur.UtilisateurBase(**user_data)
    

    def list_users(self) -> List[model_utilisateur.UtilisateurBase]:
        users_data = self.dao.get_all_users()
        return [model_utilisateur.UtilisateurBase(**u) for u in users_data]
    

    def delete_user(self, user_id: int) -> dict:
        existing_user = self.dao.get_user_by_id(user_id)
        if not existing_user:
            raise ValueError(f"Utilisateur {user_id} introuvable.")
        return self.dao.delete_user(user_id)
    

    def authenticate(self, email: str, motDePasse: str) -> model_utilisateur.UtilisateurBase:
        users = self.dao.get_all_users()
        user = next((u for u in users if u["email"] == email and u["motDePasse"] == motDePasse), None)
        if not user:
            raise ValueError("Email ou mot de passe invalide.")
        return model_utilisateur.UtilisateurBase(**user)
