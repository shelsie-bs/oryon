import time
import mysql.connector
from mysql.connector import Error
import os
from dotenv import load_dotenv

# Charger les variables d'environnement
load_dotenv()

def create_connection():
    """Crée et retourne une connexion MySQL avec retries (Docker-ready)."""
    for attempt in range(5):
        try:
            connection = mysql.connector.connect(
                host=os.getenv("DB_HOST", "localhost"),
                user=os.getenv("DB_USER", "root"),
                password=os.getenv("DB_PASSWORD", ""),
                database=os.getenv("DB_NAME", "oryon_db"),
                port=3306
            )
            if connection.is_connected():
                print(f"Connexion MySQL réussie sur {os.getenv('DB_HOST')}")
                return connection
        except Error as e:
            print(f"Tentative {attempt+1}/5 : connexion MySQL échouée ({e})")
            time.sleep(3)
    print("Impossible de se connecter à MySQL après plusieurs essais.")
    return None
