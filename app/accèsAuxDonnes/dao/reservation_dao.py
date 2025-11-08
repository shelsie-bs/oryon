from accèsAuxDonnes.database import create_connection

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


# === Supprimer une réservation ===
def delete_reservation(reservation_id):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM reservation WHERE id = %s", (reservation_id,))
    conn.commit()
    conn.close()
    return {"message": "Réservation supprimée avec succès"}
