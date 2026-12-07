import cv2
import face_recognition
import mysql.connector
import numpy as np
import os
import time
import sys
import signal
from datetime import datetime
from notifications import send_telegram_alert 

# --- Configuration initiale ---
CAMERA_URL = "http://10.161.182.99:8080/video"
DETECTION_DELAY = 3  # Délai de confirmation (en secondes) avant de prendre une décision

# Variables globales pour la gestion de la base de données
db_conn = None
cursor = None

# --- 1. Connexion à la base de données MySQL ---
def get_db_connection():
    global db_conn, cursor
    while True:
        try:
            conn = mysql.connector.connect(
                host="db",
                user="root",
                password="rootpassword",
                database="security_system"
            )
            print("Connecté à la base de données !", flush=True)
            return conn
        except mysql.connector.Error as err:
            print(f"En attente de la base de données... ({err})", flush=True)
            time.sleep(5)

# --- 2. Mise à jour de l'état du système ---
def update_system_status(status_text):
    global db_conn, cursor
    try:
        if db_conn is None or not db_conn.is_connected():
            db_conn = get_db_connection()
            cursor = db_conn.cursor()
        
        # Mise à jour du statut du système (Actif/Inactif) dans la base de données
        try:
            sql = "UPDATE system_status SET status = %s, last_updated = NOW() WHERE id = 1"
            cursor.execute(sql, (status_text,))
            db_conn.commit()
            print(f"Statut du système -> {status_text}", flush=True)
        except:
            # On ignore l'erreur si la table n'est pas encore créée pour éviter l'arrêt du script
            print("Note : La table 'system_status' n'existe pas.", flush=True)
            
    except Exception as e:
        print(f"Erreur lors de la mise à jour du statut : {e}", flush=True)

# --- 3. Gestion de l'arrêt du système (Docker stop) ---
def handle_exit(signum, frame):
    print("\nArrêt du système...", flush=True)
    update_system_status("Inactive")
    if db_conn:
        db_conn.close()
    sys.exit(0)

# Liaison des signaux d'arrêt Docker à notre fonction de nettoyage
signal.signal(signal.SIGTERM, handle_exit)
signal.signal(signal.SIGINT, handle_exit)

# --- 4. Chargement des visages autorisés en mémoire ---
def load_known_faces(path="storage/authorized"):
    known_encodings = []
    known_names = []
    
    if not os.path.exists(path):
        os.makedirs(path)
        return [], []

    print("Chargement des visages connus...", flush=True)
    for filename in os.listdir(path):
        if filename.endswith(('.jpg', '.png', '.jpeg')):
            filepath = os.path.join(path, filename)
            try:
                img = face_recognition.load_image_file(filepath)
                encodings = face_recognition.face_encodings(img)
                if len(encodings) > 0:
                    known_encodings.append(encodings[0])
                    name = os.path.splitext(filename)[0]
                    known_names.append(name)
                    print(f"   Visage chargé : {name}", flush=True)
            except Exception:
                pass
    return known_encodings, known_names

# --- 5. Logique principale du système de sécurité ---
def start_security_system():
    global db_conn, cursor
    
    # Initialisation de la base de données et mise à jour du statut
    db_conn = get_db_connection()
    cursor = db_conn.cursor()
    update_system_status("Active")

    # Chargement des encodages faciaux
    known_face_encodings, known_face_names = load_known_faces()

    # Initialisation du flux vidéo
    print(f"Connexion à la caméra : {CAMERA_URL} ...", flush=True)
    video_capture = cv2.VideoCapture(CAMERA_URL)

    if not video_capture.isOpened():
        print("ERREUR FATALE : Impossible d'accéder à la caméra. Vérifiez l'adresse IP.", flush=True)
        time.sleep(20)
        return

    print("Système démarré avec succès.", flush=True)

    # Variables pour le suivi des détections en temps réel
    current_face_start_time = None  
    detected_names_buffer = []      
    
    # Verrou pour éviter d'inonder la base de données et Telegram avec la même personne
    session_locked = False 

    while True:
        try:
            ret, frame = video_capture.read()
            if not ret:
                print("Perte du flux vidéo. Tentative de reconnexion...", flush=True)
                video_capture.release()
                time.sleep(2)
                video_capture = cv2.VideoCapture(CAMERA_URL)
                continue

            # Réduction de la taille de l'image pour accélérer le traitement (Optimisation)
            small_frame = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)
            rgb_small_frame = cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB)

            face_locations = face_recognition.face_locations(rgb_small_frame)
            
            # --- Cas 1 : Un visage est détecté devant la caméra ---
            if len(face_locations) > 0:
                
                # Première apparition du visage, on démarre le chronomètre de vérification
                if current_face_start_time is None:
                    current_face_start_time = time.time()
                    detected_names_buffer = [] 
                    session_locked = False 
                    print("Mouvement détecté. Début de l'analyse...", flush=True)

                # Si la session est déjà verrouillée (personne déjà traitée), on passe à la frame suivante
                if session_locked:
                    continue 

                # Extraction des caractéristiques faciales et identification
                face_encodings = face_recognition.face_encodings(rgb_small_frame, face_locations)
                frame_name = "Inconnu"
                
                for face_encoding in face_encodings:
                    matches = face_recognition.compare_faces(known_face_encodings, face_encoding, tolerance=0.5)
                    face_distances = face_recognition.face_distance(known_face_encodings, face_encoding)
                    if len(face_distances) > 0:
                        best_match_index = np.argmin(face_distances)
                        if matches[best_match_index]:
                            frame_name = known_face_names[best_match_index]
                
                detected_names_buffer.append(frame_name)

                # --- Vérification du délai d'attente ---
                duration = time.time() - current_face_start_time
                
                if duration >= DETECTION_DELAY:
                    # Le délai est écoulé, on prend une décision finale basée sur les frames collectées
                    
                    # Logique de décision : Si un visage connu est détecté au moins une fois, on l'autorise
                    # Cela permet de réduire les faux positifs causés par des angles de caméra difficiles
                    if "Inconnu" in detected_names_buffer:
                        unique_names = set(detected_names_buffer)
                        final_name = "Inconnu"
                        status = "Non Autorisé"
                        
                        for n in unique_names:
                            if n != "Inconnu":
                                final_name = n
                                status = "Autorisé"
                                break
                    else:
                         # Aucune correspondance trouvée sur l'ensemble des frames
                         final_name = "Inconnu"
                         status = "Non Autorisé"

                    print(f"Décision finale : {final_name} ({status})", flush=True)

                    # --- Sauvegarde des images et exécution des actions ---
                    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                    os.makedirs("storage/authorized", exist_ok=True)
                    os.makedirs("storage/intruders", exist_ok=True)

                    if status == "Autorisé":
                        # Mise à jour de la dernière image de la personne autorisée
                        save_path = f"storage/authorized/{final_name}.jpg"
                        db_image_path = f"{final_name}.jpg"
                        cv2.imwrite(save_path, frame)
                    else:
                        # Sauvegarde de l'image de l'intrus avec un horodatage unique
                        save_path = f"storage/intruders/inconnu_{timestamp}.jpg"
                        db_image_path = f"inconnu_{timestamp}.jpg"
                        cv2.imwrite(save_path, frame)
                        
                        # Envoi d'une alerte Telegram à l'administrateur
                        send_telegram_alert(save_path)

                    # Enregistrement de l'événement dans la base de données (Historique)
                    try:
                        sql = "INSERT INTO logs (person_name, status, image_path, event_time) VALUES (%s, %s, %s, NOW())"
                        val = (final_name, status, db_image_path)
                        cursor.execute(sql, val)
                        db_conn.commit()
                        print("   Événement enregistré dans la base de données.", flush=True)
                    except Exception as e:
                        print(f"   Erreur lors de l'insertion SQL : {e}", flush=True)

                    # On verrouille la session pour bloquer les détections répétitives (Mécanisme Anti-Spam)
                    session_locked = True 
                    print("Session verrouillée en attendant le départ de la personne.", flush=True)

            # --- Cas 2 : Aucun visage détecté ---
            else:
                if current_face_start_time is not None:
                    print("La personne a quitté le champ de vision. Réinitialisation du système.", flush=True)
                
                # La personne est partie, on réinitialise les variables pour la prochaine détection
                current_face_start_time = None
                detected_names_buffer = []
                session_locked = False 

        except Exception as e:
            print(f"Erreur d'exécution dans la boucle principale : {e}", flush=True)
            time.sleep(1)

if __name__ == "__main__":
    start_security_system()