#SQL_Connect and Create Database

import mysql.connector as sql

mydb = sql.connect(host='localhost',user='root',port=8888,password='Torpedo@2589')

mycursor = mydb.cursor()

#mycursor.execute("CREATE DATABASE pydb")
mycursor.execute("SHOW DATABASES")

for x in mycursor:
    print(x)
