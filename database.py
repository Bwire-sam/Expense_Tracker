import os
import psycopg2
from psycopg2.extras import RealDictCursor
from dotenv import load_dotenv

load_dotenv()

def get_connection():
    """Return a PostgreSQL connection using RealDictCursor."""

    password = os.getenv("DB_PASSWORD")
    if not password:
        raise ValueError("DB_PASSWORD environment variable not set")


    return psycopg2.connect(
        dbname=os.getenv("DB_NAME", "expense_tacker"),
        user=os.getenv("DB_USER", "postgres"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST", "localhost"),
        port=os.getenv("DB_PORT","5433"),
        cursor_factory=RealDictCursor
    )

if __name__ == "__main__":
    try:
        conn= get_connection()
        with conn.cursor() as cur:
            cur.execute("select version();")
            db_version = cur.fetchone()
            print("Connected successfully", 
                  db_version["version"])

        conn.close

    except Exception as e:
        print("Connection failed: ",e)
