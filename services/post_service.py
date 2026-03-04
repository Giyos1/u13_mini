from db.connect import DBManager


def create_post(title, content):
    with DBManager() as cur:
        cur.execute(
            """
            INSERT INTO postings (title, content)
            VALUES (%s, %s)
            """,
            (title, content)
        )


def list_posts():
    with DBManager() as cur:
        cur.execute("""
                    SELECT *
                    FROM postings
                    """)
        for row in cur:
            print(row)
