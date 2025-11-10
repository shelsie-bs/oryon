from app.accèsAuxDonnes.database import create_connection

def get_all_reservations():
    conn = create_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM reservation")
    reservations = cursor.fetchall()
    conn.close()
    return reservations

def get_reservation_by_id(reservation_id):
    conn = create_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM reservation WHERE id = %s", (reservation_id,))
    reservation = cursor.fetchone()
    conn.close()
    return reservation

''''
def insert_reservation(reservation):
    conn = create_connection()
    cursor = conn.cursor()
    sql = """
        INSERT INTO reservation (article_id, acheteur_id, dateReservation, status)
        VALUES (%s, %s, %s, %s)
    """
    values = (
        reservation.article_id,
        reservation.acheteur_id,
        reservation.dateReservation,
        reservation.status,
    )
    cursor.execute(sql, values)
    conn.commit()
    conn.close()
    return {"message": "Réservation créée avec succès"}
'''
def insert_reservation(reservation):
    conn = create_connection()
    cursor = conn.cursor()
    try:
        sql_reservation = """
            INSERT INTO reservation (id_utilisateur, date_reservation, date_limite)
            VALUES (%s, %s, %s)
        """
        cursor.execute(
            sql_reservation,
            (reservation.id_utilisateur, reservation.date_reservation, reservation.date_limite),
        )
        reservation_id = cursor.lastrowid

        sql_articles = """
            INSERT INTO reservation_article (id_reservation, id_article)
            VALUES (%s, %s)
        """
        articles_data = [(reservation_id, art.id_article) for art in reservation.articles]
        cursor.executemany(sql_articles, articles_data)

        conn.commit()
        return {"message": "Réservation créée avec succès", "id": reservation_id}

    except Exception as e:
        conn.rollback()
        raise e
    finally:
        conn.close()



# === Supprimer une réservation ===
def delete_reservation(reservation_id):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM reservation WHERE id = %s", (reservation_id,))
    conn.commit()
    conn.close()
    return {"message": "Réservation supprimée avec succès"}
