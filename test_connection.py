from database.db_connection import get_connection

conn = get_connection()

cursor = conn.cursor()

cursor.execute("PRAGMA table_info(timesheets)")

for row in cursor.fetchall():
    print(tuple(row))
