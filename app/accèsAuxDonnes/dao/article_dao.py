from  accèsAuxDonnes.database import create_connection

def get_all_articles():
    conn = create_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM article")
    result = cursor.fetchall()
    conn.close()
    return result

def get_article_by_id(article_id):
    conn = create_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM article WHERE id = %s", (article_id,))
    result = cursor.fetchone()
    conn.close()
    return result

def insert_article(article):
    conn = create_connection()
    cursor = conn.cursor()
    sql = """
        INSERT INTO article (titre, description, prix, categorie, disponible, vendeur_id)
        VALUES (%s, %s, %s, %s, %s, %s)
    """
    values = (
        article.titre,
        article.description,
        article.prix,
        article.categorie,
        article.disponible,
        article.vendeur_id,
    )
    cursor.execute(sql, values)
    conn.commit()
    conn.close()
    return {"message": "Article ajouté avec succès"}


def delete_article(article_id):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM article WHERE id = %s", (article_id,))
    conn.commit()
    conn.close()
    return {"message": "Article supprimé avec succès"}
