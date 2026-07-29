import argparse

from src.detector import LicensePlateDetector
from src.cropper import PlateCropper
from src.ocr import PlateOCR
from src.postprocess import PlatePostProcessor
from src.video_processor import VideoProcessor


def process_image(image_path):

    detector = LicensePlateDetector("models/best.pt")
    cropper = PlateCropper()
    ocr = PlateOCR()
    postprocessor = PlatePostProcessor()

    print("\nDetecting license plates...")

    results = detector.detect(image_path)

    boxes = results[0].boxes

    print(f"\nLicense Plates Detected: {len(boxes)}")

    crop_paths = cropper.crop(image_path, results)

    print("\nReading License Plates...\n")

    for i, crop_path in enumerate(crop_paths):

        text, confidence = ocr.read(crop_path)

        cleaned_text = postprocessor.clean(text)

        print("=" * 45)
        print(f"Plate {i+1}")
        print("=" * 45)
        print(f"Crop File      : {crop_path}")
        print(f"OCR Output     : {text}")
        print(f"Final Plate    : {cleaned_text}")
        print(f"Confidence     : {confidence:.2f}")
        print("=" * 45)


def process_video(video_path):

    processor = VideoProcessor("models/best.pt")
    processor.process(video_path)


def main():

    parser = argparse.ArgumentParser(
        description="Automatic Number Plate Recognition (ANPR)"
    )

    parser.add_argument(
        "--image",
        type=str,
        help="Path to input image"
    )

    parser.add_argument(
        "--video",
        type=str,
        help="Path to input video"
    )

    args = parser.parse_args()

    if args.image:
        process_image(args.image)

    elif args.video:
        process_video(args.video)

    else:
        parser.print_help()


if __name__ == "__main__":
    main()