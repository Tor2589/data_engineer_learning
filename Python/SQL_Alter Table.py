#SQL_Alter Table

import mysql.connector as sql

mydb = sql.connect(
    host='localhost',
    user='root',
    port=8888,
    password='Torpedo@2589',
    database='pydb'
    )

mycursor = mydb.cursor()
#mycursor.execute("ALTER TABLE mst_user ADD COLUMN is_active TINYINT DEFAULT 1")
mycursor.execute("DESCRIBE mst_user")

for x in mycursor:
    print(x)
