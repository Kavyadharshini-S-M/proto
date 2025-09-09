import easyocr
import cv2

reader = easyocr.Reader(['en', 'hi'])  # English + Hindi

def extract_text(image_path):
    img = cv2.imread(image_path)
    results = reader.readtext(img)
    text = " ".join([res[1] for res in results])
    return text
