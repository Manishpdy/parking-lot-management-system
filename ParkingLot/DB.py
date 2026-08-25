import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="parking_lot_db"
)

cursor = db.cursor()

print("Database Connected Successfully")