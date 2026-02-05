import cv2
import numpy as np
from time import time
from pathlib import Path
from vmbpy import *

Path("Test").mkdir(exist_ok=True)

with VmbSystem.get_instance() as vmb:
    cam = vmb.get_all_cameras()[0]
    with cam:
        last = 0.0
        i = 0

        while True:
            frame = cam.get_frame()

            arr = frame.as_numpy_ndarray()   # RGB
            arr = cv2.resize(arr, (640, 480))
            img = cv2.cvtColor(arr, cv2.COLOR_RGB2BGR)

            cv2.imshow("Live", img)

            now = time()
            if now - last >= 1.0 and i < 50 : # Capture every second, limit to 50 images
                cv2.imwrite(f"Test/img_{i:04d}.jpg", img)
                i += 1
                last = now

            if cv2.waitKey(1) & 0xFF == ord("q") :
                break

cv2.destroyAllWindows()


# Flux video et enregistrement d'images avec OpenCV
# en utilisant Vimba
# initialiser la camera
# afficher le flux video en temps reel
# quitter correctement lorsque tu clique sur "q"
# fait des captures automatiquement opencCV et enregistrer les images
# recupere les images d'un videos 