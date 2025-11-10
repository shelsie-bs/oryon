# app/services/vente_service.py
from app.accèsAuxDonnes.dao.vente_dao import insert_sale, get_sale_by_id
from app.services.models.model_vente import Vente

from datetime import date
from typing import List
from app.services.models.model_vente import VenteBase, LigneVente
from app.accèsAuxDonnes.dao.vente_dao import VenteDAO
from app.accèsAuxDonnes.dao.article_dao import ArticleDAO

class VenteService:

    def __init__(self, vente_dao: VenteDAO, article_dao: ArticleDAO):
        self.vente_dao = vente_dao
        self.article_dao = article_dao

    def create_sale(self, vente_data: VenteBase):
        lignes_finales = []
        montant_total = 0.0

        for ligne_base in vente_data.lignes:
            article = self.article_dao.get_article_by_id(ligne_base.id_article)

            if not article:
                raise ValueError(f"Article ID {ligne_base.id_article} non trouvé.")
            if article["stock"] < ligne_base.quantite:
                raise ValueError(f"Stock insuffisant pour l'article {article['titre']}.")

            prix_unitaire = article["prix"]
            montant_total += prix_unitaire * ligne_base.quantite

            ligne = LigneVente(
                id_article=ligne_base.id_article,
                quantite=ligne_base.quantite
            )
            lignes_finales.append(ligne)

        vente_a_enregistrer = VenteBase(
            id=vente_data.id,
            id_utilisateur=vente_data.id_utilisateur,
            date_vente=vente_data.date_vente or date.today(),
            lignes=lignes_finales
        )

        inserted = self.vente_dao.insert_sale(vente_a_enregistrer)

        for ligne in lignes_finales:
            self.article_dao.update_stock(ligne.id_article, -ligne.quantite)

        return {
            "message": "Vente créée avec succès",
            "vente_id": inserted.get("id", None),
            "prix_total": montant_total
        }

    def get_sale_by_id(self, sale_id: int):
        sale = self.vente_dao.get_sale_by_id(sale_id)
        if not sale:
            raise ValueError(f"Aucune vente trouvée avec l'ID {sale_id}.")
        return sale

    def list_sales(self):
        return self.vente_dao.get_all_sales()

    def delete_sale(self, sale_id: int):
        return self.vente_dao.delete_sale(sale_id)
