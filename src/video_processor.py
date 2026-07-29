import os
import cv2

from src.detector import LicensePlateDetector
from src.cropper import PlateCropper
from src.ocr_manager import OCRManager


class VideoProcessor:

    def __init__(self, model_path):
        self.detector = LicensePlateDetector(model_path)

        # Track ID -> Plate Number
        self.cropper = PlateCropper()
        self.ocr_manager = OCRManager()

    def process(self, video_path):
        cap = cv2.VideoCapture(video_path)

        if not cap.isOpened():
            print(f"Error opening video at path: {video_path}")
            return

        os.makedirs("outputs/videos", exist_ok=True)

        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        fps = cap.get(cv2.CAP_PROP_FPS)

        # Fallback for FPS in case cap.get fails to retrieve it
        if fps == 0 or fps != fps:  # Handles 0 or NaN values
            fps = 30.0

        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        output_path = "outputs/videos/output.mp4"

        fourcc = cv2.VideoWriter_fourcc(*"mp4v")
        writer = cv2.VideoWriter(
            output_path,
            fourcc,
            fps,
            (width, height)
        )

        frame_count = 0

        try:
            while True:
                ret, frame = cap.read()

                if not ret:
                    break

                # Inference on current frame
                results = self.detector.model.track(
                    frame,
                    conf=0.50,
                    persist=True,
                    tracker="bytetrack.yaml",
                    verbose=False
                )
                
                annotated = frame.copy()

                # Process detected bounding boxes
                if results[0].boxes is not None:
                    for box in results[0].boxes:
                        x1, y1, x2, y2 = map(int, box.xyxy[0])

                        # Crop the detected plate
                        plate = frame[y1:y2, x1:x2]

                        if plate.size == 0:
                            continue

                        # Check if a track ID exists for the detected box
                        track_id = int(box.id.item()) if box.id is not None else -1

                        # Skip detections that are not yet tracked
                        if track_id == -1:
                            continue

                        text = self.ocr_manager.get_plate(
                            track_id,
                            plate,
                            frame
                        )

                        # Draw bounding box
                        cv2.rectangle(
                            annotated,
                            (x1, y1),
                            (x2, y2),
                            (0, 255, 0),
                            2
                        )

                        # Draw recognized text
                        cv2.putText(
                            annotated,
                            text,
                            (x1, max(30, y1 - 10)),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            0.8,
                            (0, 255, 0),
                            2
                        )

                # Write processed frame to output video
                writer.write(annotated)

                frame_count += 1

                # Progress reporting
                if frame_count % 30 == 0:
                    if total_frames > 0:
                        percent = (frame_count / total_frames) * 100
                        print(f"Processed {frame_count}/{total_frames} frames ({percent:.1f}%)")
                    else:
                        print(f"Processed {frame_count} frames")

        finally:
            cap.release()
            writer.release()

        print("\nVideo processing complete!")
        print(f"Saved to: {output_path}")