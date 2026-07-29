from collections import Counter, defaultdict
from src.ocr import PlateOCR
from src.postprocess import PlatePostProcessor
from src.database import PlateDatabase
from src.image_saver import ImageSaver


class OCRManager:

    def __init__(self, vote_frames=5):
        self.ocr = PlateOCR()
        self.postprocessor = PlatePostProcessor()

        # Final recognized plate: {track_id: plate_text}
        self.cache = {}

        # Temporary OCR history: {track_id: [(text, confidence), ...]}
        self.history = defaultdict(list)

        # Number of OCR samples before locking
        self.vote_frames = vote_frames
        self.database = PlateDatabase()
        self.image_saver = ImageSaver()

    def get_plate(self, track_id, plate_image, frame):
        # 1. Return cached result if already finalized
        if track_id in self.cache:
            return self.cache[track_id]

        # 2. Run OCR on current frame
        raw_result = self.ocr.read(plate_image)
        if isinstance(raw_result, tuple):
            text, confidence = raw_result
        else:
            text, confidence = raw_result, 1.0

        if not text:
            return "UNKNOWN"

        # 3. Post-process and validate text
        text = self.postprocessor.clean(text)

        if not text:
            return "UNKNOWN"

        if not self.postprocessor.is_valid(text):
            print(f"Track {track_id}: Rejected invalid format -> {text}")
            return "UNKNOWN"

        # 4. Save OCR result to history
        self.history[track_id].append((text, confidence))
        print(f"Track {track_id}: Frame OCR -> {text} (conf: {confidence:.2f})")

        # 5. Wait until enough samples are accumulated
        if len(self.history[track_id]) < self.vote_frames:
            return text

        # 6. Weighted majority voting based on confidence scores
        score_board = defaultdict(float)
        for plate, conf in self.history[track_id]:
            score_board[plate] += conf

        best_plate = max(score_board, key=score_board.get)

        if not self.postprocessor.is_valid(best_plate):
            print(f"Track {track_id}: Final plate rejected -> {best_plate}")
            return "UNKNOWN"

        # Lock in cache
        self.cache[track_id] = best_plate

        # Define output path and log to database
        image_path = f"outputs/vehicles/{best_plate}.jpg"

        self.database.insert_detection(
            plate=best_plate,
            confidence=score_board[best_plate] / self.vote_frames,
            track_id=track_id,
            source="video",
            image_path=image_path
        )

        self.image_saver.save(
            best_plate,
            plate_image,
            frame
        )

        # Clear history memory for this track_id
        del self.history[track_id]

        print(f"Track {track_id}: Finalized Plate -> {best_plate}")

        return best_plate