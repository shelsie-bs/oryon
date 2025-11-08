import mysql.connector
from mysql.connector import Error
import os
from dotenv import load_dotenv

# Charger les variables d'environnement
load_dotenv()

def create_connection():
    """Crée et retourne une connexion MySQL."""
    try:
        connection = mysql.connector.connect(
            host=os.getenv("DB_HOST", "localhost"),
            user=os.getenv("DB_USER", "root"),
            password=os.getenv("DB_PASSWORD", ""),
            database=os.getenv("DB_NAME", "oryon_db")
        )
        if connection.is_connected():
            print("Connexion MySQL réussie !")
            return connection
    except Error as e:
        print(f"Erreur de connexion MySQL")
        return None
