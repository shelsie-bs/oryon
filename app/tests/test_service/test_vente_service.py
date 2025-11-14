from datetime import date
from app.services.vente_service import VenteService
from app.services.models.model_vente import VenteBase, LigneVente
from app.services.article_service import ArticleService
from app.accesAuxDonnes.dao import article_dao, vente_dao

service = VenteService(vente_dao, article_dao)
article_service = ArticleService()


def test_create_sale():
    articles = article_service.list_articles()
    assert articles, "Aucun article trouvé pour créer une vente."
    article = articles[0]

    vente_data = VenteBase(
        id_utilisateur=1,
        status="en_attente",
        date_vente=date.today(),
        lignes=[LigneVente(id_article=article.id, quantite=1)]
    )

    response = service.create_sale(vente_data)

    assert "Vente créée avec succès" in response["message"]
    assert response["vente_id"] is not None
    assert response["prix_total"] > 0

    vente_enregistree = service.get_sale_by_id(response["vente_id"])
    assert vente_enregistree is not None

def test_list_sales():
    ventes = service.list_sales()
    assert isinstance(ventes, list)


def test_get_sale_by_id():
    ventes = service.list_sales()
    if not ventes:
        test_create_sale()
        ventes = service.list_sales()

    sale = ventes[-1]
    fetched = service.get_sale_by_id(sale["id"])
    assert fetched["id"] == sale["id"]


def test_delete_sale():
    ventes = service.list_sales()
    if not ventes:
        test_create_sale()
        ventes = service.list_sales()

    last_sale = ventes[-1]
    response = service.delete_sale(last_sale["id"])
    assert "supprimée" in response["message"].lower()
