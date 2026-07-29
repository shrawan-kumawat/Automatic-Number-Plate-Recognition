from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
import sqlite3
import os
import pandas as pd

DB_PATH = "database/anpr.db"

# ---------- Statistics update (new) ----------
def update_statistics():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM detections")
    total = cursor.fetchone()[0]

    cursor.execute("SELECT source FROM detections")
    sources = cursor.fetchall()
    conn.close()

    images = sum(1 for row in sources if row[0].lower() == "image")
    videos = sum(1 for row in sources if row[0].lower() == "video")

    stats_label.config(
        text=f"Total Vehicles: {total}    Images: {images}    Videos: {videos}"
    )

# ---------- Dashboard loading ----------
def load_dashboard():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT plate, confidence, source, timestamp, image_path
        FROM detections
        ORDER BY id DESC
    """)
    rows = cursor.fetchall()
    conn.close()

    # Update total label (keep for backward compatibility)
    total_label.config(text=f"Total Vehicles : {len(rows)}")

    # Clear tree
    for item in tree.get_children():
        tree.delete(item)

    # Insert rows (first 4 columns visible, image_path hidden in 5th)
    for row in rows:
        # row = (plate, confidence, source, timestamp, image_path)
        tree.insert("", END, values=row)  # all 5 values stored

    # Update statistics label
    update_statistics()

# ---------- Image display on selection ----------
def show_image(event):
    selected = tree.focus()
    if not selected:
        return

    values = tree.item(selected)["values"]
    if not values or len(values) < 5:
        return

    image_path = values[4]   # hidden column (index 4)
    if not os.path.exists(image_path):
        return

    img = Image.open(image_path)
    img = img.resize((550, 330))
    photo = ImageTk.PhotoImage(img)

    image_label.config(image=photo)
    image_label.image = photo

# ---------- Search function ----------
def search_plate():
    plate = search_var.get().strip().upper()
    if not plate:
        tree.selection_remove(tree.selection())
        return

    for item in tree.get_children():
        values = tree.item(item)["values"]
        if values and values[0].upper() == plate:   # plate is first column
            tree.selection_set(item)
            tree.focus(item)
            tree.see(item)
            return

# ---------- Refresh function ----------
def refresh_dashboard():
    load_dashboard()
    search_var.set("")

# ---------- Export CSV function ----------
def export_csv():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        SELECT id, plate, confidence, track_id, timestamp, source, image_path
        FROM detections
        ORDER BY id DESC
    """)
    rows = cursor.fetchall()
    conn.close()

    if not rows:
        print("No data to export.")
        return

    df = pd.DataFrame(
        rows,
        columns=[
            "ID",
            "Plate",
            "Confidence",
            "Track ID",
            "Timestamp",
            "Source",
            "Image Path"
        ]
    )
    df.to_csv("detections.csv", index=False)
    print("CSV exported successfully!")

# ---------- Delete function ----------
def delete_record():
    selected = tree.focus()
    if not selected:
        print("Select a record first.")
        return

    values = tree.item(selected)["values"]
    plate = values[0]   # plate is first column

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM detections WHERE plate=?", (plate,))
    conn.commit()
    conn.close()

    load_dashboard()   # reloads and updates stats
    print(f"{plate} deleted successfully.")

# ---------- GUI construction ----------
root = Tk()
root.title("Automatic Number Plate Recognition System")
root.geometry("1200x750")
root.configure(bg="#f5f5f5")

# Title
title = Label(
    root,
    text="Automatic Number Plate Recognition System",
    font=("Segoe UI", 22, "bold"),
    bg="#f5f5f5",
    fg="#1f3b73"
)
title.pack(pady=(15, 5))

# Statistics label (new)
stats_label = Label(
    root,
    text="",
    font=("Segoe UI", 11, "bold"),
    fg="blue"
)
stats_label.pack(pady=5)

# Total vehicles label (kept for compatibility, but stats_label now covers it)
total_label = Label(
    root,
    text="",
    font=("Segoe UI", 16, "bold"),
    bg="#f5f5f5"
)
total_label.pack(pady=(0, 15))

# ---------- Search Frame ----------
search_frame = Frame(root, bg="#f5f5f5")
search_frame.pack(pady=10)

search_var = StringVar()

Label(
    search_frame,
    text="Search Plate:",
    font=("Segoe UI", 11, "bold"),
    bg="#f5f5f5"
).pack(side=LEFT, padx=5)

search_entry = Entry(
    search_frame,
    textvariable=search_var,
    font=("Segoe UI", 11),
    width=25
)
search_entry.pack(side=LEFT, padx=5)

# Buttons
Button(
    search_frame,
    text="Search",
    command=search_plate,
    font=("Segoe UI", 10, "bold"),
    bg="#1976D2",
    fg="white",
    padx=10
).pack(side=LEFT, padx=5)

Button(
    search_frame,
    text="Refresh",
    command=refresh_dashboard,
    font=("Segoe UI", 10, "bold"),
    bg="#2E7D32",
    fg="white",
    padx=10
).pack(side=LEFT, padx=5)

Button(
    search_frame,
    text="Export CSV",
    command=export_csv,
    font=("Segoe UI", 10, "bold"),
    bg="#FF9800",
    fg="white",
    padx=10
).pack(side=LEFT, padx=5)

Button(
    search_frame,
    text="Delete",
    command=delete_record,
    font=("Segoe UI", 10, "bold"),
    bg="#D32F2F",
    fg="white",
    padx=10
).pack(side=LEFT, padx=5)

# ---------- Treeview (table) ----------
tree = ttk.Treeview(
    root,
    columns=("Plate", "Confidence", "Source", "Timestamp", "ImagePath"),  # 5 columns
    show="headings"
)
tree.heading("Plate", text="Plate")
tree.heading("Confidence", text="Confidence")
tree.heading("Source", text="Source")
tree.heading("Timestamp", text="Timestamp")
tree.heading("ImagePath", text="")   # hidden heading

# Set column widths
tree.column("Plate", width=150)
tree.column("Confidence", width=100)
tree.column("Source", width=100)
tree.column("Timestamp", width=200)
tree.column("ImagePath", width=0, stretch=False)   # hide the column

tree.pack(fill=BOTH, expand=True, padx=15)

tree.bind("<<TreeviewSelect>>", show_image)

# Image preview label
image_label = Label(root)
image_label.pack(pady=10)

# Load initial data
load_dashboard()

root.mainloop()