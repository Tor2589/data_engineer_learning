
# Pandas ->
# Pandas is a Python library used for working with data sets.
# Pandas can clean messy data sets, and make them readable and relevant.
'''
Pandas gives you answers about the data. Like:

Is there a correlation between two or more columns?
What is average value?
Max value?
Min value?
Pandas are also able to delete rows that are not relevant, or contains wrong values, like empty or NULL values.
This is called cleaning the data.
'''
#---------------Reading data from CSV-----------
import pandas as pd

new = pd.read_csv('data.csv')
print(new)

new1 = new.to_string()
print(new1)

a = pd.read_csv('data.csv')
print(a)   # When large data python will give first 5 and last 5 rows only
print(a.to_string())  # We can use to_string to get all data
print(pd.options.display.max_rows)

mydata = pd.read_csv('data.csv')
print(mydata.head(2))   # if we dont pass 2 then by default 5 will be printed
print(mydata.tail(2))
print(mydata.info())   # will give details of file

#-------------Dataframes---------------------------------
dataset = {
    'car' : ['BMW','AUDI','Lambo'],
    'bikes':['Apache','310','TVS']
    }

myprinter = pd.DataFrame(dataset)   #  Making our own data set and view using pandas
print(myprinter)

mydata = {
    'car' : ['audi','toyota','swift','cyan','range'],
    'bike': ['rtr','ns','tvs','access','torque']
    }

a = pd.DataFrame(mydata)
print(a)
print(a.loc[0])   # accessing value by row number
print(a.loc[[0,1]])

b = pd.DataFrame(mydata, index = ['A','B','C','D','E'])   # We use index to give row definition
print(b)
print(b.loc['A']) # accessing value by row index definition

#---------------Series----------------------------------
a = [1,2,9]
myseries = pd.Series(a)
print('\n',myseries)
print(myseries[1])    # will print 2 as it is in first index

#--------------Series and Label-------------------------
mylabelwithseries = pd.Series(a, index = ['a','b','c']) # Now instead of serial number 1,2,3 it will print a,b,c with values 1,2,9
print(mylabelwithseries)
print(mylabelwithseries['b']) # access values with created label
#---------------Key/Value Objects as Series---------------------

mykvs = pd.Series({'name':'sagar','lastname':'gupta','age':24}) # Here keys of the dictionary become the labels. 
print(mykvs)
a = pd.Series(mykvs, index = ['name','age'])  #So we can access using key/label
print(a)

#----------------------------Reading JSON---------------------------
a = pd.read_json('person.json')
print(a)
print(a.to_string())

# JSON = Python Dictionary
# JSON format is same as python dictionary. e.g.->
data1 = {
  "Duration":{
    "0":60,
    "1":60,
    "2":60,
    "3":45,
    "4":45,
    "5":60
  },
  "Pulse":{
    "0":110,
    "1":117,
    "2":103,
    "3":109,
    "4":117,
    "5":102
  },
  "Maxpulse":{
    "0":130,
    "1":145,
    "2":135,
    "3":175,
    "4":148,
    "5":127
  },
  "Calories":{
    "0":409,
    "1":479,
    "2":340,
    "3":282,
    "4":406,
    "5":300
  }
}

df = pd.DataFrame(data1)
print(df)

































