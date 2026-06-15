import csv

recruiters = [
    {
        "name": "Praveen Kumar",
        "role": "Java Developer",
        "email": "example@gmail.com"
    }
]

with open("recruiters.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["name", "role", "email"]
    )

    writer.writeheader()
    writer.writerows(recruiters)

print("CSV file created successfully!")