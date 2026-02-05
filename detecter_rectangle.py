import cv2
from vmbpy import *
from pathlib import Path
import cv2
from vmbpy import *
Path("Test_rectangle").mkdir(exist_ok=True)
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
            
            key = cv2.waitKey(1) & 0xFF
            if key == ord("q") :
                break
            if key == ord("c"):
                cv2.imwrite(f"Test_rectangle/img_rectangle{i:04d}.jpg", img)
                i += 1

cv2.destroyAllWindows()

# détecter le rectangle de votre feuille et déterminer le rapport pixel/mm.
# dimensions du rectangle = 170*120 mm