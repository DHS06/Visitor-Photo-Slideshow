
from database import init_db
from database import get_db_connection

if __name__ == "__main__":
    init_db()

connection = get_db_connection()
connection.execute("PRAGMA journal_mode = WAL")

connection.execute("""
    CREATE INDEX IF NOT EXISTS idx_photos_visitor
    ON photos(visitor_id)
""")

connection.execute("""
    CREATE INDEX IF NOT EXISTS idx_photos_active
    ON photos(is_active, consent_given)
""")
connection.execute("""
    CREATE INDEX IF NOT EXISTS idx_photos_visitor
    ON photos(visitor_id)
""")

connection.execute("""
    CREATE INDEX IF NOT EXISTS idx_photos_active
    ON photos(is_active, consent_given)
""")
connection.commit()
connection.close()