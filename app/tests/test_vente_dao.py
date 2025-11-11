from app.accesAuxDonnes.dao.vente_dao import *

class Ligne:
    def __init__(self, id_article, quantite):
        self.id_article = id_article
        self.quantite = quantite

class Vente:
    def __init__(self):
        self.id_utilisateur = 3
        self.prixTotal = 29.98
        self.date_vente = "2025-11-11"
        self.status = "en_attente"
        self.lignes = [Ligne(3, 4)]

def test_insert_sale():
    vente = Vente()
    result = insert_sale(vente)
    assert "créée" in result["message"].lower()

def test_get_all_sales():
    ventes = get_all_sales()
    assert isinstance(ventes, list)
