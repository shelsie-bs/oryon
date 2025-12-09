from app.accesAuxDonnes.database import create_connection
from app.services.models.model_utilisateur import Utilisateur
from app.services.security import get_password_hash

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

def get_user_by_name(user_name):
    conn = create_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Utilisateur WHERE nom = %s", (user_name,))
    user = cursor.fetchone()
    conn.close()
    return user

def update_user_statut(user_id: int, actif:bool):
    conn = create_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("UPDATE Utilisateur SET actif = %s WHERE id = %s",(actif,user_id))
    conn.commit() 
    cursor.execute("SELECT * FROM Utilisateur WHERE id = %s", (user_id,))
    user = cursor.fetchone()
    conn.close()
    return user

def insert_user(user):
    conn = create_connection()
    cursor = conn.cursor(dictionary=True)

    # --- Supporte str ET SecretStr ---
    mot_de_passe = (
        user.motDePasse.get_secret_value()
        if hasattr(user.motDePasse, "get_secret_value")
        else user.motDePasse
    )

    hashed_password = get_password_hash(mot_de_passe)

    sql = """
        INSERT INTO Utilisateur (nom, prenom, email, motDePasse, role, actif)
        VALUES (%s, %s, %s, %s, %s, %s)
    """
    values = (
        user.nom,
        user.prenom,
        user.email,
        hashed_password,
        user.role,
        user.actif,
    )

    cursor.execute(sql, values)
    conn.commit()
    user_id = cursor.lastrowid
    conn.close()

    return {
        "id": user_id,
        "nom": user.nom,
        "prenom": user.prenom,
        "email": user.email,
        "motDePasse": hashed_password,
        "role": user.role,
        "actif": user.actif,
    }


def get_user_by_email(email):
    conn = create_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Utilisateur WHERE email = %s", (email,))
    user = cursor.fetchone()
    conn.close()
    return user

'''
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
'''

def delete_user(user_id):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM Utilisateur WHERE id = %s", (user_id,))
    conn.commit()
    conn.close()
    return {"message": "Utilisateur supprimé avec succès"}
