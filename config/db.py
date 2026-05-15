import psycopg2

try:
    conn = psycopg2.connect(
        database="pyCrudAgency",
        user="postgres",
        password="1234",
        host="localhost",
        port="5432"
    )

    cur = conn.cursor()

    cur.execute("SELECT version();")

    db_version = cur.fetchone()

    print(f"Conectando ao PostgreSQL: {db_version}")

    cur.close()

except Exception as e:
    print(f"Error: {e}")
finally:
    if conn is not None:
        conn.close()