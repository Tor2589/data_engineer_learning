#SQL_Insert

import mysql.connector as sql

mydb = sql.connect(
    host='localhost',
    user='root',
    port=8888,
    password='Torpedo@2589',
    database='pydb'
    )

mycursor = mydb.cursor()

insertQuery = "INSERT INTO mst_user (name,age,role,dept,is_active) VALUES (%s,%s,%s,%s,%s)"

inserQueryPlaceholderValue = [
    ("Sagar",24,"Super Admin","Infra",1),
    ("Torpedo",23,"Admin","IT",1)
    ]
#mycursor.executemany(insertQuery,inserQueryPlaceholderValue) # For multiple insert we use executemany for single row we can use execute
#mydb.commit()
print(mycursor.rowcount, "was inserted.") #2 was inserted.

