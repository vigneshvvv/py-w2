import csv

with open("studentDetails.csv", "r") as file:
    reader = csv.reader(file)
    next(reader)
    for row in reader:
        print("ID: ", row[0])
        print("Name: :" , row[1])
        print("Depratment: ", row[2])
        print("marks: ", row[3])


