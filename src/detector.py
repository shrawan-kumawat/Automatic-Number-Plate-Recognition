from ultralytics import YOLO
import cv2
import os


class LicensePlateDetector:

    def __init__(self, model_path):
        self.model = YOLO(model_path)

    def detect(self, image_path, conf=0.50):

        results = self.model.predict(
            source=image_path,
            conf=conf,
            verbose=False
        )

        # Draw detection boxes
        annotated = results[0].plot()

        # Create output folder if it doesn't exist
        os.makedirs("outputs/detections", exist_ok=True)

        filename = os.path.basename(image_path)

        output_path = os.path.join(
            "outputs",
            "detections",
            filename
        )

        cv2.imwrite(output_path, annotated)

        print(f"Detection image saved to: {output_path}")

        return results