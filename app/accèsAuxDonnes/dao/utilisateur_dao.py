from app.accèsAuxDonnes.database import create_connection

def get_all_users():
    conn = create_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM utilisateur")
    users = cursor.fetchall()
    conn.close()
    return users

def get_user_by_id(user_id):
    conn = create_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM utilisateur WHERE id = %s", (user_id,))
    user = cursor.fetchone()
    conn.close()
    return user


def insert_user(user):
    conn = create_connection()
    cursor = conn.cursor()
    sql = """
        INSERT INTO utilisateur (nom, email, prenom, password, role, active)
        VALUES (%s, %s, %s, %s, %s)
    """
    cursor.execute(sql, (user.nom,user.prenom, user.email, user.password, user.role, user.active))
    conn.commit()
    conn.close()
    return {"message": "Utilisateur ajouté avec succès"}


def delete_user(user_id):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM utilisateur WHERE id = %s", (user_id,))
    conn.commit()
    conn.close()
    return {"message": "Utilisateur supprimé avec succès"}
