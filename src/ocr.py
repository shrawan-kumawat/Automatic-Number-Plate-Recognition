import cv2
import easyocr
import numpy as np


class PlateOCR:
    def __init__(self):
        print("Loading EasyOCR...")
        self.reader = easyocr.Reader(['en'], gpu=False)

    def read(self, image_input):
        """
        Reads text from a license plate.

        Parameters:
            image_input:
                - image file path (str)
                - OpenCV image (numpy.ndarray)

        Returns:
            (text, confidence)
        """

        # If input is a file path
        if isinstance(image_input, str):
            image = cv2.imread(image_input)

        # If input is already an OpenCV image
        elif isinstance(image_input, np.ndarray):
            image = image_input.copy()

        else:
            return None, 0.0

        if image is None:
            return None, 0.0

        variants = []

        # Original
        variants.append(image)

        # Grayscale
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        variants.append(gray)

        # Upscaled
        upscaled = cv2.resize(
            gray,
            None,
            fx=2,
            fy=2,
            interpolation=cv2.INTER_CUBIC
        )
        variants.append(upscaled)

        best_text = None
        best_conf = 0.0

        for img in variants:

            results = self.reader.readtext(img)

            if not results:
                continue

            candidate = max(results, key=lambda x: x[2])

            if candidate[2] > best_conf:
                best_conf = float(candidate[2])
                best_text = candidate[1]

        return best_text, best_conf