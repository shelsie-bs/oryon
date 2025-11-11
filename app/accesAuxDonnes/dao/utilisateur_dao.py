from app.accesAuxDonnes.database import create_connection

def get_all_users():
    conn = create_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Utilisateur")
    users = cursor.fetchall()
    conn.close()
    return users

def get_user_by_id(user_id):
    conn = create_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Utilisateur WHERE id = %s", (user_id,))
    user = cursor.fetchone()
    conn.close()
    return user


def insert_user(user):
    conn = create_connection()
    cursor = conn.cursor()
    sql = """
        INSERT INTO Utilisateur (nom, prenom, email, motDePasse, role, actif)
        VALUES (%s, %s, %s, %s, %s, %s)
    """
    cursor.execute(sql, (user.nom, user.prenom, user.email, user.motDePasse, user.role, user.actif))
    conn.commit()
    user_id = cursor.lastrowid
    conn.close()
    return {"message": "Utilisateur ajouté avec succès", "id": user_id}


def delete_user(user_id):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM Utilisateur WHERE id = %s", (user_id,))
    conn.commit()
    conn.close()
    return {"message": "Utilisateur supprimé avec succès"}
