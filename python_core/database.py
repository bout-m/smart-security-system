import mysql.connector
from datetime import datetime
import time

# --- Nouvelle configuration de connexion (Docker) ---
DB_CONFIG = {
    'host': "db",             # <--- Changement majeur : utilisation du nom du service Docker au lieu de localhost
    'user': "root",
    'password': "rootpassword", # <--- Mot de passe requis pour le conteneur Docker
    'database': "security_system"
}

# --- Fonction d'attente de la base de données ---
# (Comme le conteneur Python peut démarrer avant la base de données, nous avons ajouté un mécanisme de réessai)
def get_db_connection():
    retries = 5
    while retries > 0:
        try:
            conn = mysql.connector.connect(**DB_CONFIG)
            return conn
        except mysql.connector.Error as err:
            print(f"En attente de la base de données... ({err})")
            time.sleep(5) # Attendre 5 secondes avant la prochaine tentative
            retries -= 1
    return None

def insert_log(name, status, image_filename):
    try:
        # Utilisation de notre nouvelle fonction de connexion robuste
        conn = get_db_connection()
        if conn is None:
            print("Impossible de se connecter à la base de données")
            return

        cursor = conn.cursor()

        # Le reste de la logique d'insertion reste inchangé
        sql = "INSERT INTO logs (person_name, status, image_path, event_time) VALUES (%s, %s, %s, %s)"
        current_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        val = (name, status, image_filename, current_time)
        
        cursor.execute(sql, val)
        conn.commit()
        
        print(f"Enregistré dans MySQL : {name} | {status}")
        
        cursor.close()
        conn.close()

    except mysql.connector.Error as err:
        print(f"Erreur de base de données : {err}")

# Mise à jour de l'état du système en utilisant la connexion robuste
def update_system_status(status):
    try:
        conn = get_db_connection() # <-- Utilisation de la connexion avec réessai
        if conn is None: return

        cursor = conn.cursor()
        sql = "UPDATE system_state SET status = %s, last_update = %s WHERE id = 1"
        current_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        cursor.execute(sql, (status, current_time))
        conn.commit()
        print(f"Mise à jour du statut du système : {status}")
        cursor.close()
        conn.close()
    except mysql.connector.Error as err:
        print(f"Erreur lors de la mise à jour du statut : {err}")