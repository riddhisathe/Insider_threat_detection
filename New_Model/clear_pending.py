import mysql.connector
import getpass

password = getpass.getpass('MySQL password: ')

conn = mysql.connector.connect(
    host='localhost',
    user='root',
    password=password,
    database='InsiderThreatDB'
)

cursor = conn.cursor()
cursor.execute("DELETE FROM alert_logs WHERE IsAcknowledged = 0")
deleted = cursor.rowcount
conn.commit()
cursor.close()
conn.close()

print(f"✓ Deleted {deleted} pending alerts")
