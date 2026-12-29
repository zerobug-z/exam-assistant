import psycopg

from config import settings

# Connect to an existing database
with psycopg.connect(settings.database_url) as conn:


    with conn.cursor() as cur:
        cur.execute("""
          SELECT 1
            """)

        print(cur.fetchone())