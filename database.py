
import os
import sqlite3

# Get project directory
BASE_DIR = os.path.abspath(os.path.dirname(__file__))

# Database folder
INSTANCE_DIR = os.path.join(BASE_DIR, "instance")

# Database file path
DATABASE_PATH = os.path.join(
    INSTANCE_DIR,
    "visitor_slideshow.db"
)


# Connect to database

def get_db_connection():

    os.makedirs(INSTANCE_DIR, exist_ok=True)

    connection = sqlite3.connect(
        DATABASE_PATH,
        timeout=10
    )

    connection.row_factory = sqlite3.Row

    # Enable foreign key checking
    connection.execute("PRAGMA foreign_keys = ON")

    # Wait up to 10 seconds if the database is busy
    connection.execute("PRAGMA busy_timeout = 10000")

    return connection


# Initialize database
def init_db():

    connection = get_db_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS visitors (
            visitor_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS photos (
            photo_id INTEGER PRIMARY KEY AUTOINCREMENT,
            visitor_id INTEGER NOT NULL,
            filename TEXT NOT NULL UNIQUE,
            original_filename TEXT NOT NULL,
            file_size INTEGER NOT NULL,
            consent_given INTEGER NOT NULL DEFAULT 0,
            is_active INTEGER NOT NULL DEFAULT 1,
            uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            FOREIGN KEY (visitor_id)
            REFERENCES visitors(visitor_id)
            ON DELETE CASCADE
        )
    """)

    connection.commit()

    connection.close()

    print("Database initialized successfully!")


# Get visitor photos
def get_visitor_photos(visitor_id):

    connection = get_db_connection()

    photos = connection.execute(
        """
        SELECT * FROM photos
        WHERE visitor_id = ?
        AND is_active = 1
        AND consent_given = 1
        ORDER BY uploaded_at DESC
        """,
        (visitor_id,)
    ).fetchall()

    connection.close()

    return photos
