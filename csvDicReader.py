import csv

with open("studentDetails.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        # print(row["name"])
        # print(row)
        if (row["id"] == 102):
            print(row)