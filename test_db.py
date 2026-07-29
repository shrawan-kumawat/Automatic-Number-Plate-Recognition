from src.database import PlateDatabase

db = PlateDatabase()

rows = db.get_all()

print(f"Total Records: {len(rows)}\n")

for row in rows:
    print(row)