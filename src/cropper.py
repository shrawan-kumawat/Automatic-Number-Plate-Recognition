import os
import cv2


class PlateCropper:
    def __init__(self):
        os.makedirs("outputs/crops", exist_ok=True)

    def crop(self, image_path, results):
        """
        Crop all detected license plates.

        Args:
            image_path: Path to original image
            results: YOLO detection results

        Returns:
            List of cropped image paths
        """

        image = cv2.imread(image_path)

        crop_paths = []

        boxes = results[0].boxes

        for i, box in enumerate(boxes):

            x1, y1, x2, y2 = map(int, box.xyxy[0])

            crop = image[y1:y2, x1:x2]

            crop_name = f"plate_{i+1}.jpg"

            crop_path = os.path.join(
                "outputs",
                "crops",
                crop_name
            )

            cv2.imwrite(crop_path, crop)

            crop_paths.append(crop_path)

        return crop_paths