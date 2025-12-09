from app.accesAuxDonnes.dao.utilisateur_dao import *

class User:
    def __init__(self):
        self.nom = "Doe"
        self.prenom = "John"
        self.email = "johnadoe@test.com"
        self.motDePasse = "secret"
        self.role = "acheteur"
        self.actif = True

"""
def test_insert_user():
    user = User()
    result = insert_user(user)
    assert "ajouté" in result["message"].lower()
"""
def test_get_all_users():
    users = get_all_users()
    assert isinstance(users, list)

def test_get_user_by_id():
    users = get_all_users()
    if users:
        user = get_user_by_id(users[0]["id"])
        assert user is not None

def test_delete_user():
    users = get_all_users()
    if users:
        result = delete_user(users[-1]["id"])
        assert "supprimé" in result["message"].lower()
