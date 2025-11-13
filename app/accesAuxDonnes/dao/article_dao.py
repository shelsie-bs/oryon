from  app.accesAuxDonnes.database import create_connection

def get_all_articles():
    conn = create_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Article")
    result = cursor.fetchall()
    conn.close()
    return result

def get_article_by_id(article_id):
    conn = create_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Article WHERE id = %s", (article_id,))
    result = cursor.fetchone()
    conn.close()
    return result

def get_article_by_category(article_category):
    conn = create_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Article WHERE categorie = %s", (article_category,))
    result = cursor.fetchall()
    conn.close()
    return result

def get_article_by_title(article_title):
    conn = create_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Article WHERE titre = %s", (article_title,))
    result = cursor.fetchone()
    conn.close()
    return result

def insert_article(article):
    conn = create_connection()
    cursor = conn.cursor()
    sql = """
        INSERT INTO Article (titre, description, prix, categorie, disponible, id_utilisateur)
        VALUES (%s, %s, %s, %s, %s, %s)
    """
    values = (
        article.titre,
        article.description,
        article.prix,
        article.categorie,
        article.disponible,
        article.id_utilisateur,
    )
    cursor.execute(sql, values)
    conn.commit()
    conn.close()
    return {"message": "Article ajouté avec succès"}


def delete_article(article_id):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM Article WHERE id = %s", (article_id,))
    conn.commit()
    conn.close()
    return {"message": "Article supprimé avec succès"}


#Gestion stock pour vente
def get_stock(article_id):
    """Retourne le stock disponible pour un article."""
    conn = create_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT stock FROM Article WHERE id = %s", (article_id,))
    result = cursor.fetchone()
    conn.close()
    return result["stock"] if result else None


def update_stock(article_id, quantite):
    """
    Met à jour le stock d’un article (positif ou négatif selon le besoin).
    Exemple : -2 = vente de 2 unités.
    """
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE Article SET stock = stock + %s WHERE id = %s", (quantite, article_id))
    conn.commit()
    conn.close()
    return {"message": "Stock mis à jour"}