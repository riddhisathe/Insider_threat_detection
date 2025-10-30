"""Test alert creation and API"""
import mysql.connector
import requests
from datetime import datetime

# Get password
import getpass
password = getpass.getpass('MySQL password: ')

# Connect to database
conn = mysql.connector.connect(
    host='localhost',
    user='root',
    password=password,
    database='InsiderThreatDB'
)

cursor = conn.cursor()

# Create test alert
query = """INSERT INTO alert_logs 
           (IPAddress, Timestamp, EventType, Severity, Description, DeviceName)
           VALUES (%s, %s, %s, %s, %s, %s)"""

values = ('10.97.105.172', datetime.now(), 'usb_connection', 'Medium', 
          'TEST: USB device connected', 'Test Device')

cursor.execute(query, values)
alert_id = cursor.lastrowid
conn.commit()

print(f"✓ Alert created with ID: {alert_id}")

# Test API trigger
try:
    response = requests.post('http://localhost:5000/api/trigger_alert', 
                           json={'alert_id': alert_id}, timeout=2)
    print(f"✓ API response: {response.json()}")
except Exception as e:
    print(f"✗ API call failed: {e}")

# Check if alert exists
cursor.execute("SELECT * FROM alert_logs WHERE AlertID=%s", (alert_id,))
alert = cursor.fetchone()
print(f"✓ Alert in database: {alert}")

cursor.close()
conn.close()
