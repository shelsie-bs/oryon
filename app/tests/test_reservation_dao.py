from app.accesAuxDonnes.dao.reservation_dao import *

class ArticleLink:
    def __init__(self, id_article):
        self.id_article = id_article

class Reservation:
    def __init__(self):
        self.id_utilisateur = 3               # ⚠️ doit exister dans ta table Utilisateur
        self.date_reservation = "2025-11-12"  # ✅ format compatible avec DATE
        self.date_limite = "2025-11-20"
        self.status = "en_cours"
        self.articles = [ArticleLink(3)]      # ⚠️ Article 1 doit exister dans Article


def test_insert_reservation():
    """Teste l’insertion d’une réservation complète avec un article lié."""
    r = Reservation()
    result = insert_reservation(r)
    
    assert "créée" in result["message"].lower()
    assert "id" in result
    assert isinstance(result["id"], int)
    

def test_get_all_reservations():
    res = get_all_reservations()
    assert isinstance(res, list)
