from app.accèsAuxDonnes.database import create_connection

def get_all_sales():
    conn = create_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM vente")
    sales = cursor.fetchall()
    conn.close()
    return sales

def get_sale_by_id(sale_id):
    conn = create_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM vente WHERE id = %s", (sale_id,))
    sale = cursor.fetchone()
    conn.close()
    return sale

def insert_sale(vente_model):
    conn = create_connection()
    cursor = conn.cursor()

    try:
        sql_vente = """
            INSERT INTO vente (id_utilisateur, id_acheteur, prix_total, date_vente, status)
            VALUES (%s, %s, %s, %s, %s)
        """

        prix_total = vente_model.calculer_prix_total(vente_model.articles)

        cursor.execute(
            sql_vente,
            (
                vente_model.id_utilisateur,
                vente_model.id_acheteur,
                prix_total,
                vente_model.date_vente,
                getattr(vente_model, "status", "en_attente"),
            ),
        )

        vente_id = cursor.lastrowid

        sql_ligne = """
            INSERT INTO ligne_vente (vente_id, id_article, quantite)
            VALUES (%s, %s, %s)
        """
        lignes_a_inserer = [
            (vente_id, ligne.id_article, ligne.quantite)
            for ligne in vente_model.lignes
        ]

        cursor.executemany(sql_ligne, lignes_a_inserer)
        conn.commit()

        return {"message": "Ventes enregistrées avec succès", "id": vente_id}

    except Exception as e:
        conn.rollback()
        raise e

    finally:
        conn.close()

'''def insert_sale(sale):
    conn = create_connection()
    cursor = conn.cursor()
    sql = """
        INSERT INTO vente (article_id, acheteur_id, vendeur_id, prixTotal, dateVente, status)
        VALUES (%s, %s, %s, %s, %s, %s)
    """
    values = (
        sale.article_id,
        sale.acheteur_id,
        sale.vendeur_id,
        sale.prixTotal,
        sale.dateVente,
        sale.status,
    )
    cursor.execute(sql, values)
    conn.commit()
    conn.close()
    return {"message": "Vente enregistrée avec succès"}
'''

def delete_sale(sale_id):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM vente WHERE id = %s", (sale_id,))
    conn.commit()
    conn.close()
    return {"message": "Vente supprimée avec succès"}
