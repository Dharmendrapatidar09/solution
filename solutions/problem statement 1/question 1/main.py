
import requests
import sqlite3
import os

# Get the exact folder location of main.py
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Database will be created in the same folder
DB_PATH = os.path.join(BASE_DIR, "books.db")

API_URL = "https://openlibrary.org/search.json?q=python&limit=5"


# Create database and table
def create_table():

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT,
            publication_year INTEGER,
            api_book_id TEXT UNIQUE
        )
    """)

    conn.commit()
    conn.close()

    print("Database and table ready!")


# Fetch books from external API
def fetch_books():

    response = requests.get(API_URL, timeout=15)
    response.raise_for_status()

    data = response.json()

    return data.get("docs", [])


# Store books in database
def store_books(books):

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    for book in books:

        title = book.get("title", "Unknown")

        authors = book.get("author_name", [])
        author = authors[0] if authors else "Unknown"

        year = book.get("first_publish_year")
        book_id = book.get("key")

        cursor.execute("""
            INSERT OR IGNORE INTO books
            (title, author, publication_year, api_book_id)
            VALUES (?, ?, ?, ?)
        """, (title, author, year, book_id))

    conn.commit()
    conn.close()

    print("Books inserted successfully!")


# Display books from database
def display_books():

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, title, author, publication_year
        FROM books
    """)

    records = cursor.fetchall()

    print("\n========== BOOK DETAILS ==========\n")

    for book in records:

        print("ID:", book[0])
        print("Title:", book[1])
        print("Author:", book[2])
        print("Publication Year:", book[3])
        print("----------------------------------")

    print("Total Books:", len(records))

    conn.close()


# Main program
if __name__ == "__main__":

    print("Database location:", DB_PATH)

    try:
        # Step 1: Create database and table
        create_table()

        # Step 2: Fetch API data
        print("\nFetching books from API...")

        books = fetch_books()

        if books:

            print("API data fetched successfully!")

            # Step 3: Store data
            store_books(books)

            # Step 4: Display stored data
            display_books()

        else:
            print("No books found!")

    except requests.exceptions.RequestException as error:
        print("API Error:", error)

    except sqlite3.Error as error:
        print("Database Error:", error)
