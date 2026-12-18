
import sqlite3
import random

DB_NAME = "students.db"


# Step 1: Create database and table
def create_database():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            marks INTEGER NOT NULL
        )
    """)

    conn.commit()
    conn.close()


# Step 2: Generate and insert 5 random students
def insert_students():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # Check if students already exist
    cursor.execute("SELECT COUNT(*) FROM students")
    count = cursor.fetchone()[0]

    if count == 0:

        names = [
            "Rahul", "Aman", "Priya", "Neha",
            "Rohit", "Piyush", "Ankit", "Sneha",
            "Vikas", "Karan"
        ]

        students = random.sample(names, 5)

        for name in students:

            marks = random.randint(30, 100)

            cursor.execute("""
                INSERT INTO students (name, marks)
                VALUES (?, ?)
            """, (name, marks))

        print("5 students inserted successfully!")

    else:
        print("Students already exist in database.")

    conn.commit()
    conn.close()


# Step 3: Fetch student records from database
def get_students():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    conn.close()

    return students
