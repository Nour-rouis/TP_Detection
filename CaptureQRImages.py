from pathlib import Path
from qreader import QReader

import cv2
from vmbpy import *
Path("ImageBiellte").mkdir(exist_ok=True)

qreader = QReader()
with VmbSystem.get_instance() as vmb:
    cam = vmb.get_all_cameras()[0]
    i = 0
    with cam:

        while True:
            frame = cam.get_frame()

            arr = frame.as_numpy_ndarray()   # RGB
            arr = cv2.resize(arr, (640, 480))
            img = cv2.cvtColor(arr, cv2.COLOR_RGB2BGR)

            cv2.imshow("Live", img)            
            
            decoded_text = qreader.detect_and_decode(image=img)
            print("Decoded QR Code text:", decoded_text)
            key = cv2.waitKey(1) & 0xFF
            if key == ord("c"):
                cv2.imwrite(f"ImageBiellte/img_{i:04d}.jpg", img)
                i += 1
            if key == ord("q") :
                break

cv2.destroyAllWindows()