#SQL_Create Table

import mysql.connector as sql

mydb = sql.connect(
    host='localhost',
    user='root',
    port=8888,
    password='Torpedo@2589',
    database='pydb'
    )

mycursor = mydb.cursor()
mycursor.execute("CREATE TABLE mst_user (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(100), age INT, role VARCHAR(50), dept VARCHAR(50))")
mycursor.execute("SHOW TABLES")

for x in mycursor:
    print(x)
