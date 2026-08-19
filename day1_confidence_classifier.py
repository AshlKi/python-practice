def classify_confidence(score):
    if score >= 0.7:
        return "High"
    else:
        return "Low"

import csv
with open("prediction.csv", "r") as file:
    reader = csv.reader(file)
    next(reader)
    for row in reader:
        try:
            print(f"{row[0]}:{float(row[1])*100}% {classify_confidence(float(row[1]))}")
        except ValueError:
            print(f"{row[0]}: invalid confidence data")
