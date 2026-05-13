import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="bhargavi",
    database="library_db"
)

cursor = con.cursor()
print("databases connected successfully")