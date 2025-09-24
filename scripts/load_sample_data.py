import os, psycopg2, pathlib

DATABASE_URL = os.getenv("DATABASE_URL_RAW", "dbname=qaops user=postgres password=postgres host=localhost port=5432")

def run_sql_file(path):
    with open(path, "r") as f:
        sql = f.read()
    with psycopg2.connect(DATABASE_URL) as conn:
        with conn.cursor() as cur:
            cur.execute(sql)
        conn.commit()

if __name__ == "__main__":
    root = pathlib.Path(__file__).resolve().parents[1] / "sql"
    run_sql_file(root / "init.sql")
    run_sql_file(root / "sample_data.sql")
