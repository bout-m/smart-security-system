# python_core/notifications.py
import requests
import os

# --- Configuration de l'API Telegram ---
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN", "")

# Liste des identifiants (Chat IDs) des administrateurs à notifier (séparés par des virgules)
CHAT_IDS = [cid.strip() for cid in os.getenv("TELEGRAM_CHAT_IDS", "").split(",") if cid.strip()]

def send_telegram_alert(image_path):
    if not TELEGRAM_TOKEN or not CHAT_IDS:
        print("Alerte Telegram ignorée : TELEGRAM_TOKEN ou TELEGRAM_CHAT_IDS non configuré.")
        return

    print("Envoi de la notification Telegram aux administrateurs...")
    
    url_photo = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendPhoto"
    
    try:
        if os.path.exists(image_path):
            # Lecture de l'image en mémoire une seule fois pour optimiser l'envoi multiple
            with open(image_path, "rb") as img_file:
                file_data = img_file.read()

            # Itération sur la liste des administrateurs pour envoyer l'alerte à chacun
            for user_id in CHAT_IDS:
                try:
                    # Préparation des données (Payload) de la requête
                    files = {"photo": ("alert.jpg", file_data)}
                    data = {"chat_id": user_id, "caption": "ALERTE : Visage intrus détecté !"}
                    
                    # Envoi de la requête HTTP POST à l'API Telegram
                    response = requests.post(url_photo, data=data, files=files)
                    
                    if response.status_code == 200:
                        print(f"Notification envoyée avec succès à l'ID : {user_id}")
                    else:
                        print(f"Erreur lors de l'envoi à l'ID {user_id} : {response.text}")
                        print("Indication : Vérifiez si l'utilisateur a bien initié la conversation avec le bot (/start).")
                
                except Exception as e_user:
                    print(f"Erreur de connexion pour l'ID {user_id} : {e_user}")

        else:
            print("Erreur : Le fichier photo de l'intrus est introuvable sur le disque.")

    except Exception as e:
        print(f"Erreur générale lors du processus de notification : {e}")