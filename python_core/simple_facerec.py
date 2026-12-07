# simple_facerec.py
import face_recognition
import cv2
import os
import glob
import numpy as np

class SimpleFacerec:
    def __init__(self):
        self.known_face_encodings = []
        self.known_face_names = []
        # Facteur de redimensionnement pour accélérer le traitement vidéo (Optimisation)
        self.frame_resizing = 0.25

    def load_encoding_images(self, images_path):
        """
        Chargement des images depuis le répertoire et extraction des encodages faciaux.
        """
        if not os.path.exists(images_path):
            print(f"Erreur : Le dossier '{images_path}' est introuvable.")
            print("Veuillez créer le dossier correspondant.")
            return

        images_path = glob.glob(os.path.join(images_path, "*.*"))

        print(f"{len(images_path)} image(s) trouvée(s) pour l'encodage.")

        for img_path in images_path:
            img = cv2.imread(img_path)
            rgb_img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

            # Extraction du nom du fichier pour l'utiliser comme identifiant (nom de la personne)
            basename = os.path.basename(img_path)
            (filename, ext) = os.path.splitext(basename)
            
            img_encoding = face_recognition.face_encodings(rgb_img)

            # Vérification si un visage a bien été détecté dans l'image
            if len(img_encoding) > 0:
                img_encoding = img_encoding[0]
                self.known_face_encodings.append(img_encoding)
                self.known_face_names.append(filename)
                print(f"Visage chargé et encodé avec succès : {filename}")
            else:
                print(f"Échec de l'encodage (aucun visage détecté) pour l'image : {filename}")

    def detect_known_faces(self, frame):
        # Redimensionnement de la frame pour optimiser la vitesse de détection en temps réel
        small_frame = cv2.resize(frame, (0, 0), fx=self.frame_resizing, fy=self.frame_resizing)
        
        # Conversion de l'image BGR (format OpenCV) en RGB (format face_recognition)
        rgb_small_frame = cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB)
        
        # Détection des positions des visages et extraction de leurs encodages
        face_locations = face_recognition.face_locations(rgb_small_frame)
        face_encodings = face_recognition.face_encodings(rgb_small_frame, face_locations)

        face_names = []
        for face_encoding in face_encodings:

            # Comparaison du visage détecté avec notre base de visages connus
            matches = face_recognition.compare_faces(self.known_face_encodings, face_encoding)
            name = "Unknown"

            # Calcul de la distance euclidienne pour trouver la meilleure correspondance
            # Plus la distance est petite, plus la ressemblance est forte
            face_distances = face_recognition.face_distance(self.known_face_encodings, face_encoding)
            best_match_index = np.argmin(face_distances)
            
            if matches[best_match_index]:
                name = self.known_face_names[best_match_index]
            
            face_names.append(name)

        # Ajustement des coordonnées des visages pour correspondre à la taille de la frame originale
        face_locations = np.array(face_locations)
        face_locations = face_locations / self.frame_resizing
        return face_locations.astype(int), face_names