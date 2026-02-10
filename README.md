# TP_Detection

Ce TP porte sur l’acquisition d’images, la détection de QR codes et la détection de formes géométriques à l’aide d’OpenCV.

## Fichiers
## TP1_cam.py

    Acquisition du flux vidéo avec OpenCV en utilisant Vimba
    
    Initialisation de la caméra
    
    Affichage du flux vidéo en temps réel
    
    Quitter proprement l’application en appuyant sur q
    
    Capture automatique d’images et enregistrement avec OpenCV

## CaptureQRImages.py

    Détection en temps réel du texte du QR code présent sur la pièce
    
    Lorsque le QR code est correctement détecté et lisible, l’image est enregistrée en appuyant sur c

## stockTexteQRcsv.py

    À partir des images de pièces capturées précédemment
    
    Détection du texte des QR codes
    
    Stockage des résultats dans le fichier TexteQRCode.csv

## detecter_rectangle.py

    Capture d’une image à l’aide de la caméra
    
    Enregistrement de l’image dans le dossier image_rectangle en appuyant sur c

## draw_contours.ipynb

    Détection du rectangle à l’aide du filtre de Canny
    
    Calcul du rapport mm/pixel (largeur et hauteur)
    
    Détection des cercles avec HoughCircles
    
    Affichage des cercles détectés sur l’image
