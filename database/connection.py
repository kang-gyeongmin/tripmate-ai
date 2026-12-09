
import os

import psycopg2
from dotenv import load_dotenv

load_dotenv()

def get_connection():
    conn = psycopg2.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD") or None,
    )
    return conn


if __name__ == "__main__":
    try:
        conn = get_connection()
        print("PostgreSQL 연결 성공!")

        cursor = conn.cursor()
        cursor.execute("SELECT current_database();")
        result = cursor.fetchone()

        print("현재 데이터베이스:", result[0])

        cursor.close()
        conn.close()

    except Exception as e:
        print("연결 실패:", e)
