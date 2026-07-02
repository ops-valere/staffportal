"""Initialize the dashboard SQLite database from db/schema.sql and seed it
with default data from db/seed.sql.
"""
import sqlite3
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import settings


def main():
    schema_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'db', 'schema.sql')
    seed_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'db', 'seed.sql')

    if os.path.exists(settings.DB_PATH):
        print(f"DB already exists at {settings.DB_PATH}, skipping init.")
        print("Delete it first if you want a fresh start.")
        return

    conn = sqlite3.connect(settings.DB_PATH)
    try:
        with open(schema_path) as f:
            conn.executescript(f.read())
        print(f"Created schema in {settings.DB_PATH}")

        if os.path.exists(seed_path):
            with open(seed_path) as f:
                conn.executescript(f.read())
            print("Loaded seed data")
        conn.commit()
    finally:
        conn.close()


if __name__ == '__main__':
    main()
