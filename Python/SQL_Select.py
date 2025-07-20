#SQL_Select
'''
| Method              | What it does                          | When to use                             |
| ------------------- | ------------------------------------- | --------------------------------------- |
| `fetchone()`        | Gets **1 row at a time**              | Use in a loop or for single-row queries |
| `fetchall()`        | Gets **all rows at once** (as a list) | Use when you want everything at once    |
| `for row in cursor` | Iterates through all rows             | Best for streaming large result sets    |
'''

import mysql.connector as sql

mydb = sql.connect(
    host='localhost',
    user='root',
    port=8888,
    password='Torpedo@2589',
    database='pydb'
    )

mycursor = mydb.cursor()
mycursor.execute("SELECT * FROM mst_user")

#Direct iteration (streaming-style) This directly iterates over the result set — row by row.
#It automatically fetches rows from the server as needed. Memory-efficient for large results. Cannot reuse the cursor after this for fetching again
for x in mycursor:
    print(x)

#Fetch all into memory, Fetch Everything at Once. It loads all rows into memory at once and gives you a list of tuples.
#You can loop over it, slice it, inspect it, etc. But: it may consume a lot of memory for large datasets. Useful when you want to reuse or manipulate the data
#Not good for millions of rows (can crash memory)
result = mycursor.fetchall()
for y in result:
    print(y)

#If a row is available → returns it as a tuple
result1 = mycursor.fetchone()
for z in result1:
    print(z)

'''
we cant get two print result because once we iterate over a cursor, it's empty — .fetchall() finds nothing left to fetch.
cursor is exhausted in print(x)— we can’t call .fetchall() afterward.

in pandas we will likely to use fetchall():
e.g.-> 
import pandas as pd

mycursor.execute("SELECT * FROM mst_user")
rows = mycursor.fetchall()
columns = [desc[0] for desc in mycursor.description]

df = pd.DataFrame(rows, columns=columns)
print(df)
'''

''' Error Handling
try:
    mycursor.execute("SELECT * FROM mst_user")
except sql.Error as e:
    print("Error occurred:", e)
'''

'''Parameterized Query Example (Safe INSERT)
sql_query = "INSERT INTO mst_user (name, age) VALUES (%s, %s)"
val = ("Sagar", 28)
mycursor.execute(sql_query, val)
'''

'''Closing Resources
mycursor.close()
mydb.close()
'''



