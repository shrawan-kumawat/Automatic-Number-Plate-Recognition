from src.database import PlateDatabase

db = PlateDatabase()

plate = input("Enter Plate Number: ").upper()

result = db.search_plate(plate)

if result:

    print("\nVehicle Found!\n")

    for row in result:
        print(row)

else:
    print("\nVehicle Not Found")