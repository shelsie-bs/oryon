from accèsAuxDonnes.database import create_connection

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

def insert_sale(sale):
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

def delete_sale(sale_id):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM vente WHERE id = %s", (sale_id,))
    conn.commit()
    conn.close()
    return {"message": "Vente supprimée avec succès"}
