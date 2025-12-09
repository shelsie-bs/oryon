from app.accesAuxDonnes.database import create_connection

def get_all_reservations():
    conn = create_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Reservation")
    reservations = cursor.fetchall()
    conn.close()
    return reservations

def get_reservation_by_id(reservation_id):
    conn = create_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Reservation WHERE id = %s", (reservation_id,))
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
            INSERT INTO Reservation (id_utilisateur, date_reservation, date_limite, status)
            VALUES (%s, %s, %s, %s)
        """
        cursor.execute(
            sql_reservation,
            (reservation.id_utilisateur, reservation.date_reservation, reservation.date_limite, reservation.status),
        )
        reservation_id = cursor.lastrowid

        sql_articles = """
            INSERT INTO Reservation_Article (id_Reservation, id_Article)
            VALUES (%s, %s)
        """
        cursor.executemany(sql_articles, [(reservation_id, a.id_article) for a in reservation.articles])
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
    cursor.execute("DELETE FROM Reservation WHERE id = %s", (reservation_id,))
    conn.commit()
    conn.close()
    return {"message": "Réservation supprimée avec succès"}
