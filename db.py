import psycopg
from config import settings

# Connect to an existing database
def counting_rows():
    with psycopg.connect(settings.database_url) as conn:


        with conn.cursor() as cur:
            cur.execute("""
                SELECT COUNT(*) FROM chunk
                        """)
            print(cur.fetchone())



def create_table():
    with psycopg.connect(settings.database_url) as conn:
        with conn.cursor() as cur:
            cur.execute("""
             CREATE TABLE IF NOT EXISTS chunk (
             id serial PRIMARY KEY,
             file_name TEXT not null ,
             page_number INT not null ,
             text TEXT not null
); 
               """)


def save_chunks(file_name: str, list_of_chunks: list):
    with psycopg.connect(settings.database_url) as conn:
        with conn.cursor() as cur:
            cur.execute(
                "DELETE FROM chunk WHERE file_name = %s",
                (file_name,),
            )
            for chunk in list_of_chunks:
                cur.execute(
                    """
                    INSERT INTO chunk (file_name, page_number, text)
                    VALUES (%s, %s, %s)
                    """,
                    (file_name, chunk.page_number, chunk.text),
                )
def drop_table():
    with psycopg.connect(settings.database_url) as conn:


        with conn.cursor() as cur:
            cur.execute("""
                DROP TABLE chunk
                        """)

