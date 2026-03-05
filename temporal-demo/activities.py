from temporalio import activity
import psycopg
from datetime import datetime, timezone

DB_CONN = "postgresql://root:35BWKE%40hKas%21@192.168.1.142:2665/app"


@activity.defn
async def insert_news(title: str, text: str, dateload: str) -> int:
    # Activity может делать I/O (БД/HTTP/etc)
    with psycopg.connect(DB_CONN) as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO psb.newsapi (title, text, dateload)
                VALUES (%s, %s, %s)
                RETURNING id
                """,
                (title, text, dateload),
            )
            new_id = cur.fetchone()[0]
        conn.commit()
    return int(new_id)


@activity.defn
async def now_iso() -> str:
    # Время лучше брать в activity (а не в workflow), чтобы не нарушать детерминизм
    return datetime.now(timezone.utc).isoformat()