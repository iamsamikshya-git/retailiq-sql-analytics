import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",           # your MySQL username
    password="",  # your MySQL password
    database="retailiq"
)

if conn.is_connected():
    print("✅ Connected to MySQL successfully!")
    conn.close()
else:
    print("❌ Connection failed")