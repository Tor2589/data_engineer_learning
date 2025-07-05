import pandas as pd

mydata = pd.read_csv('data.csv')
print(mydata.head(2))   # if we dont pass 2 then by default 5 will be printed
print(mydata.tail(2))
print(mydata.info())   # will give details of file
