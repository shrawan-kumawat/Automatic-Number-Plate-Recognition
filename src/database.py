import os
import sqlite3
from datetime import datetime

class PlateDatabase:
    def __init__(self, db_path="database/anpr.db"):
        self.db_path = db_path
        dir_name = os.path.dirname(self.db_path)
        if dir_name:
            os.makedirs(dir_name, exist_ok=True)
        self.create_database()

    def create_database(self):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS detections(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                plate TEXT,
                confidence REAL,
                track_id INTEGER,
                timestamp TEXT,
                source TEXT,
                image_path TEXT
            )
            """)
            conn.commit()

    def insert_detection(self, plate, confidence, track_id, source, image_path):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT id FROM detections WHERE plate = ? AND source = ?",
                (plate, source)
            )
            if cursor.fetchone():
                print(f"{plate} already logged for {source}. Skipping...")
                return

            cursor.execute("""
            INSERT INTO detections (
                plate, confidence, track_id, timestamp, source, image_path
            )
            VALUES (?, ?, ?, ?, ?, ?)
            """, (
                plate,
                confidence,
                track_id,
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                source,
                image_path
            ))
            conn.commit()

    def get_all(self):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM detections ORDER BY id DESC")
            return cursor.fetchall()

    def search_plate(self, plate):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM detections WHERE plate = ?", (plate,))
            return cursor.fetchall()