
import oracledb

conn = oracledb.connect(
    user="STAGING",
    password="qwertyuiop",
    dsn="localhost:1521/ORCLPDB1"
)

cursor = conn.cursor()
cursor.execute("SELECT COUNT(*) FROM book_summaries")
count = cursor.fetchone()[0]
print(f" Records found in book_summaries: {count}")
cursor.close()
conn.close()