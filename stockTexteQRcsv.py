import csv
from qreader import QReader
import cv2
from pathlib import Path

qreader = QReader()
path_images = Path("./ImageBiellte")

with open('TextQRcode.csv', 'w', newline='') as csvfile:
    fieldnames = ['QR_ID', 'Val1', 'Val2', 'Val3']
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    writer.writeheader()

    for img_path in path_images.glob("*.jpg"):
        img = cv2.cvtColor(cv2.imread(str(img_path)), cv2.COLOR_BGR2RGB)
        decoded_text = qreader.detect_and_decode(image=img)

        print(f"Decoded QR Code text from {img_path.name}:", decoded_text)

        v1 = v2 = v3 = None
        
        if decoded_text and decoded_text[0] is not None:
            values = decoded_text[0].split(',')

            v1 = values[0]
            v2 = values[1]
            v3 = values[2]

            print(f"Extracted values: Val1={v1}, Val2={v2}, Val3={v3}")

        writer.writerow({
            'QR_ID': img_path.name,
            'Val1': v1,
            'Val2': v2,
            'Val3': v3
        })
