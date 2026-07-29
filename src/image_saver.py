import os
import cv2


class ImageSaver:

    def __init__(self):
        os.makedirs("outputs/detections", exist_ok=True)
        os.makedirs("outputs/vehicles", exist_ok=True)

    def save(self, plate, plate_crop, frame):

        plate_path = f"outputs/detections/{plate}.jpg"
        vehicle_path = f"outputs/vehicles/{plate}.jpg"

        if not os.path.exists(plate_path):
            cv2.imwrite(plate_path, plate_crop)

        if not os.path.exists(vehicle_path):
            cv2.imwrite(vehicle_path, frame)