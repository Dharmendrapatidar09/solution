
import sqlite3
from pathlib import Path

# Get current folder path
BASE_DIR = Path(__file__).resolve().parent

# Database path
DB_NAME = BASE_DIR / "users.db"


# Step 1: Create database and users table
def create_database():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL
        )
    """)

    conn.commit()
    conn.close()

    print("Database created successfully!")


# Step 2: Insert users into database
def insert_users(users):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    inserted = 0

    for user in users:

        try:
            cursor.execute("""
                INSERT INTO users (name, email)
                VALUES (?, ?)
            """, (user["name"], user["email"]))

            inserted += 1

        except sqlite3.IntegrityError:
            print(f"Duplicate email skipped: {user['email']}")

    conn.commit()
    conn.close()

    print(f"{inserted} users inserted successfully!")


# Step 3: Fetch all users from database
def get_users():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users")

    records = cursor.fetchall()

    conn.close()

    return records


# Step 4: Delete all users (optional)
def delete_all_users():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("DELETE FROM users")

    conn.commit()
    conn.close()

    print("All users deleted successfully!")
