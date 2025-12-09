from  app.accesAuxDonnes.database import create_connection

def get_all_Token():
    conn = create_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Token")
    result = cursor.fetchall()
    conn.close()
    return result

def get_token_by_id(id):
    conn = create_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Token WHERE id = %s AND is_revoked = FALSE;", (id,))
    result = cursor.fetchone()
    conn.close()
    return result

def get_token_by_user_id(user_id):
    conn = create_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Token WHERE utilisateur_id = %s AND is_revoked = FALSE;", (user_id,))
    result = cursor.fetchall()
    conn.close()
    return result

def insert_token(token):
    conn = create_connection()
    cursor = conn.cursor()
    sql = """
        INSERT INTO Token (refresh_token, is_revoked, id_utilisateur)
        VALUES (%s, %s, %s, %s)
    """
    values = (
        token.token_refresh,
        token.expire_at,
        token.is_revoked,
        token.id_utilisateur,
    )
    cursor.execute(sql, values)
    conn.commit()
    conn.close()
    return {"message": "Token créé avec succès"}


def delete_token(token_id):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM Token WHERE id = %s", (token_id,))
    conn.commit()
    conn.close()
    return {"message": "Token supprimé avec succès"}



def revoke_token(id_token):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE Token SET is_revoked = true + %s WHERE id = %s", (id_token))
    conn.commit()
    conn.close()
    return {"message": "Token révoqué"}