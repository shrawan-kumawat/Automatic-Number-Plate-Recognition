import tkinter as tk
from tkinter import ttk
import sqlite3

from PIL import Image
from PIL import ImageTk          # Fixed: was ImageTk3

DB_PATH = "database/anpr.db"

def search():
    plate = plate_entry.get().strip().upper()

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM detections
        WHERE plate = ?
    """, (plate,))

    row = cursor.fetchone()
    conn.close()

    result_box.delete(1.0, tk.END)

    if row:
        # Show detection details
        result_box.insert(
            tk.END,
            f"ID          : {row[0]}\n"
            f"Plate       : {row[1]}\n"
            f"Confidence  : {row[2]:.2f}\n"
            f"Track ID    : {row[3]}\n"
            f"Timestamp   : {row[4]}\n"
            f"Source      : {row[5]}\n"
        )

        # Try to display the image
        image_path = row[6]
        try:
            img = Image.open(image_path)
            img = img.resize((350, 220))
            photo = ImageTk.PhotoImage(img)
            image_label.config(image=photo)
            image_label.image = photo   # keep a reference
        except Exception:
            # If image fails to load, clear the label
            image_label.config(image="")
            image_label.image = None
    else:
        # No matching plate found
        result_box.insert(tk.END, "Vehicle Not Found.")
        image_label.config(image="")
        image_label.image = None

# GUI setup
root = tk.Tk()
root.title("ANPR Search")
root.geometry("500x350")

ttk.Label(root, text="Plate Number").pack(pady=10)

plate_entry = ttk.Entry(root, width=30)
plate_entry.pack()

ttk.Button(root, text="Search", command=search).pack(pady=10)

result_box = tk.Text(root, height=12, width=55)
result_box.pack()

image_label = tk.Label(root)
image_label.pack(pady=10)

root.mainloop()