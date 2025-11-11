from app.accesAuxDonnes.database import create_connection

def get_all_sales():
    conn = create_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Vente")
    sales = cursor.fetchall()
    conn.close()
    return sales

def get_sale_by_id(sale_id):
    conn = create_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Vente WHERE id = %s", (sale_id,))
    sale = cursor.fetchone()
    conn.close()
    return sale

def insert_sale(vente):
    conn = create_connection()
    cursor = conn.cursor()
    try:
        sql_vente = """
            INSERT INTO Vente (id_utilisateur, prixTotal, date_vente, status)
            VALUES (%s, %s, %s, %s)
        """
        cursor.execute(sql_vente, (vente.id_utilisateur, vente.prixTotal, vente.date_vente, vente.status))
        vente_id = cursor.lastrowid

        sql_lignes = """
            INSERT INTO LigneVente (id_Vente, id_Article, quantite)
            VALUES (%s, %s, %s)
        """
        lignes = [(vente_id, l.id_article, l.quantite) for l in vente.lignes]
        cursor.executemany(sql_lignes, lignes)

        conn.commit()
        return {"message": "Vente créée avec succès", "id": vente_id}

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
    cursor.execute("DELETE FROM Vente WHERE id = %s", (sale_id,))
    conn.commit()
    conn.close()
    return {"message": "Vente supprimée avec succès"}
