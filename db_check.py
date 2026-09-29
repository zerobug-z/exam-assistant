import psycopg

from config import settings

with psycopg.connect(settings.DATABASE_URL) as conn:
    with conn.cursor() as cur:
        cur.execute("SELECT version()")
        row = cur.fetchone()
        print(row[0])

