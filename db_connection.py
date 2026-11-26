import mysql.connector

# Connect Python with MySQL
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="YOUR_MYSQL_PASSWORD",
    database="employee_db"
)

if mydb.is_connected():
    print("MySQL Connected Successfully!")

