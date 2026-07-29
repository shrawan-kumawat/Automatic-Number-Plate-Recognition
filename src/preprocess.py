import cv2


class PlatePreprocessor:
    """
    Enhances cropped license plate images before OCR.
    """

    def process(self, image_path):

        image = cv2.imread(image_path)

        if image is None:
            return None

        # Convert to grayscale
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

        # Upscale image (2x)
        gray = cv2.resize(
            gray,
            None,
            fx=2,
            fy=2,
            interpolation=cv2.INTER_CUBIC
        )

        # Reduce noise
        gray = cv2.GaussianBlur(gray, (3, 3), 0)

        # Adaptive threshold
        processed = cv2.adaptiveThreshold(
            gray,
            255,
            cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
            cv2.THRESH_BINARY,
            31,
            15
        )

        return processed