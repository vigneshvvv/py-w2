import csv

with open("studentDetails.csv", "a", newline="") as file:
    fieldNames = ["id", "name", "Department", "Marks"]
    writer = csv.DictWriter(file, fieldnames=fieldNames)
    writer.writerow({
        "id": 110,
        "name": "Akshay",
        "Department": "Mech",
        "Marks": 450 
    })
    print("written successfully")