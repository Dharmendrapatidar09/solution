
import csv
from pathlib import Path

from database import (
    create_database,
    insert_users,
    get_users
)


# Get current file directory
BASE_DIR = Path(__file__).resolve().parent


# Step 1: Create database
create_database()


# Step 2: Read CSV file
users = []

csv_path = BASE_DIR / "users.csv"

try:

    with open(
        csv_path,
        "r",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        reader = csv.DictReader(file)

        # Normalize CSV column headers
        if reader.fieldnames is None:
            raise ValueError("CSV file is empty or missing headers.")

        reader.fieldnames = [
            header.strip().lower()
            for header in reader.fieldnames
        ]

        # Check required columns
        if "name" not in reader.fieldnames or "email" not in reader.fieldnames:
            raise ValueError(
                "CSV must contain name and email columns."
            )

        print("CSV Headers:", reader.fieldnames)

        for row in reader:

            name = row["name"].strip()
            email = row["email"].strip()

            # Skip empty rows
            if name and email:

                users.append({
                    "name": name,
                    "email": email
                })


    # Step 3: Insert users into database
    if users:

        insert_users(users)

    else:
        print("No valid users found in CSV file.")


    # Step 4: Fetch records from database
    records = get_users()


    # Step 5: Display database records
    print("\nUsers stored in database:")
    print("-" * 50)

    for record in records:

        print(f"ID: {record[0]}")
        print(f"Name: {record[1]}")
        print(f"Email: {record[2]}")

        print("-" * 50)


except FileNotFoundError:

    print("Error: users.csv file not found!")

except Exception as e:

    print("Error:", e)
