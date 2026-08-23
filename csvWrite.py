import csv

with open("studentDetails.csv", "a", newline="") as file:
    sample = csv.writer(file)

    sample.writerow([109, "Aryan", "IT", 400])

    print("file written successfully")

