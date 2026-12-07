import numpy as np

def check_head_pose(landmarks):
    # Extraction des points clés du visage (Nez et contours de la mâchoire)
    nose_tip = landmarks['nose_bridge'][3] # L'extrémité du nez (le bout du nez)
    jaw_left = landmarks['chin'][0]        # Le point extrême gauche de la mâchoire
    jaw_right = landmarks['chin'][16]      # Le point extrême droit de la mâchoire

    # Calcul de la distance euclidienne entre le nez et chaque côté de la mâchoire
    dist_left = np.linalg.norm(np.array(nose_tip) - np.array(jaw_left))
    dist_right = np.linalg.norm(np.array(nose_tip) - np.array(jaw_right))

    # Calcul du ratio pour déterminer l'orientation de la tête
    ratio = dist_right / dist_left

    # Analyse du ratio pour déduire la direction du regard
    if ratio < 0.6:
        return "RIGHT"  # La personne regarde vers la droite
    elif ratio > 1.4:
        return "LEFT"   # La personne regarde vers la gauche
    else:
        return "CENTER" # La personne regarde droit devant (face à la caméra)