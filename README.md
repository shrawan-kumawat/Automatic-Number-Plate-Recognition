# Automatic Number Plate Recognition (ANPR)

An AI-powered Automatic Number Plate Recognition (ANPR) system that detects vehicles, localizes license plates, extracts plate text using Optical Character Recognition (OCR), and stores recognized vehicles in a searchable database with an interactive dashboard.

The system supports both image and video inputs, tracks vehicles across frames, improves OCR accuracy through multi-frame voting, validates Indian vehicle registration formats, and automatically saves vehicle snapshots for future reference.

---

## Features

- Vehicle detection using YOLO
- License plate detection
- OCR using EasyOCR
- Multi-frame OCR voting for improved accuracy
- Indian number plate validation and post-processing
- Vehicle tracking in videos
- Automatic SQLite database storage
- Duplicate detection prevention
- Vehicle image saving
- Interactive Tkinter dashboard
- Search vehicles by registration number
- Export detection records to CSV
- Delete records from the database
- Vehicle image preview
- Statistics panel showing total detections
- Supports both images and videos

---

## Tech Stack

| Category | Technology |
|----------|------------|
| Programming Language | Python 3 |
| Object Detection | Ultralytics YOLO |
| OCR | EasyOCR |
| Computer Vision | OpenCV |
| Object Tracking | ByteTrack |
| Database | SQLite3 |
| GUI | Tkinter |
| Image Processing | NumPy |
| Data Export | Pandas |

---

## System Architecture

```text
                 Input Image / Video
                         │
                         ▼
                Vehicle Detection (YOLO)
                         │
                         ▼
             License Plate Detection (YOLO)
                         │
                         ▼
                  Plate Image Cropping
                         │
                         ▼
                    EasyOCR Recognition
                         │
                         ▼
          Post-processing & Plate Validation
                         │
                         ▼
          Multi-frame OCR Voting (Videos)
                         │
                         ▼
              SQLite Database Storage
                         │
                         ▼
         Interactive Dashboard & Search
```

---

## Project Structure

```text
Automatic-Number-Plate-Recognition/
│
├── app.py                     # Main application
├── dashboard.py               # GUI dashboard
├── search_plate.py            # Search vehicle by plate
├── test_db.py                 # Database viewer
├── requirements.txt
├── README.md
│
├── database/
│   └── anpr.db
│
├── data/
│   ├── images/
│   └── videos/
│
├── models/
│   └── best.pt
│
├── outputs/
│   ├── crops/
│   ├── detections/
│   ├── vehicles/
│   └── videos/
│
├── src/
│   ├── database.py
│   ├── detector.py
│   ├── ocr.py
│   ├── ocr_manager.py
│   ├── postprocess.py
│   ├── tracker.py
│   ├── video_processor.py
│   └── ...
│
└── screenshots/
```
---


## Installation

### Clone the repository

```bash
git clone https://github.com/<your-username>/Automatic-Number-Plate-Recognition.git

cd Automatic-Number-Plate-Recognition
```

### Create a virtual environment

```bash
python -m venv venv
```

### Activate the virtual environment

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

---

## Usage

### Detect number plate from an image

```bash
python app.py --image data/images/car.jpg
```

### Detect number plates from a video

```bash
python app.py --video data/videos/highway.mp4
```

### Open the dashboard

```bash
python dashboard.py
```

### Search a vehicle

```bash
python search_plate.py
```

### View database records

```bash
python test_db.py
```

---

## Screenshots

### Dashboard

![Dashboard](screenshots/dashboard.png)

---

### Image Detection

![Image Detection](screenshots/image_detection.png)

---

### Video Detection

![Video Detection](screenshots/video_detection.png)

---

### Search

![Search](screenshots/search.png)

---

### Vehicle Preview

![Vehicle Preview](screenshots/vehicle_preview.png)

---

## Database Schema

The system stores every recognized vehicle in an SQLite database.

| Column | Description |
|---------|-------------|
| id | Unique record ID |
| plate | Recognized registration number |
| confidence | OCR confidence score |
| track_id | Tracking ID assigned during video processing |
| timestamp | Detection timestamp |
| source | Image or Video |
| image_path | Saved vehicle image path |

---

## Future Improvements

- Real-time CCTV/IP camera support
- REST API using FastAPI
- Web dashboard
- Multi-camera vehicle tracking
- Automatic vehicle owner lookup (where legally permitted)
- License plate blacklist/whitelist alerts
- Email/SMS notifications
- Cloud database integration
- Docker deployment
- GPU-accelerated OCR

---

## Author

**Shrawan Kumawat**

Final Year B.Tech – Electronics and Communication Engineering

GitHub: https://github.com/<shrawan-kumawat>

LinkedIn: https://linkedin.com/in/<shrawankumawat>

---

## License

This project is licensed under the MIT License.