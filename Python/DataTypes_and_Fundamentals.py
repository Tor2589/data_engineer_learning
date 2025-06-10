x = "Hello Sagar"               #String
x = 'Hello Sagar'               #String
x = 100                         #int
x = 99.99                       #float
x = -35.533                     #float
x = 35e3                        #float
x = -87.7e100                   #float
x = 99j                         #complex where j is imaginary
x = ["L1","L2","L3"]            #List
x = ("T1","T2","T3")            #touples
x = {"S1","S2","S3"}            #set
x = frozenset({"S1","S2","S3"}) #FrozenSet
x = {"name":"sagar","age":24}   #Dictnory
x = range(9)                    #Range
x = True                        #Bool
x = False                       #Bool
x = b"sagar"                    #bytes
x = bytearray(9)                #bytearray
x = memoryview(bytes(9))         #memoryview
x = None                        #nonetype


x = str(3)     # like a casting
y = int("3")
z = float (3)

'''as a comment''' """ can be used both"""

print(x)
print(y)
print(z)

print(type(x))  # to check data type
print(type(y))
print(type(z))

#Random Number
import random
print(random.randrange(1, 10),"This is random")

#defining variables
myvar = 'sagar'
my_var = 'sagar'
_my_var = 'sagar'
myVar = 'sagar'
MYVAR = 'sagar'
myvar2 = 'sagar'
A= 'sagar'
a = 'sagar' #a and A are two different variables

 
b,c,d = 1,2,3 #can define values to multiple var at once
print(b,c,d) 

e=f=g = 5
print(e,f,g)

sagar = ("test1","test2","test3")
a,b,c = sagar
print(a,b,c)
print (a + b + c) #concatenate or perform maths using operators
print (a +" "+ b + c + " using +") #add empty " " to add space or add custom text
print (a,b,c,"Using , to concat instead of + , adds a space also")

#replace string
a = "Hello, World!"
print(a.replace("H", "J"))

#split string using ,
a = "Hello, World!"
print(a.split(","))

#upper case
a = "Hello, World!"
print(a.upper()) #same as lower for lowercase

#trim or remove white space
a = " Hello, World! "
print(a.strip()) # returns "Hello, World!"

#String format or Fstring
name = 'Sagar'
age = 24
txt = f"My name is {name}, I am {age}"
print(txt)

price = 59
txt = f"The price is {price:.2f} dollars"
print(txt) # for decimals

txt = f"The price is {20 * 59} dollars"
print(txt)  #perform maths

#Encoding
txt = "My name is Sagar"
print(txt.encode(encoding="ascii",errors="backslashreplace"))
print(txt.encode(encoding="ascii",errors="ignore"))
print(txt.encode(encoding="ascii",errors="namereplace"))
print(txt.encode(encoding="ascii",errors="replace"))
print(txt.encode(encoding="ascii",errors="xmlcharrefreplace"))

#type conversion
t1 = 1
t2 = 2.3
t3 = 1j

ct1 = float(t1)
ct2 = int(t2)
ct3 = str(t3)

print(ct1,ct2,ct3)

#Normal Variable
a1  = "normal_string"

def myfun():
    a1 = "new string"
    print (a1)
myfun() #returns new string

print(a1) #returns normal_string

# Global Variable
a1  = "normal_string"

def myfun():
    global a1
    a1 = "new string"
    print (a1)
myfun() #returns new string

print(a1) #now it returns new string because it is global

# String Range
i1 = 'This is test code'
print(i1[1])

i1 = 'This is test code'
print(i1[1:4])

i1 = 'This is test code'
print(i1[:5])

i1 = 'This is test code'
print(i1[2:])

i1 = 'This is test code'
print(i1[-5:-2])

b1='this is len of 17'
print(len(b1))

# Iterate using for :
for x in 'test':
    print(x)

s = 'test'
if 'e' in s:
    print('present')

txt = 'sagar'
if 'S' not in txt:
    print('absent')

#bool

a = 200
b = 33

if b > a:
  print("b is greater than a")
else:
  print("b is not greater than a")

#true bool
print(bool("Hello"))
print(bool(15))
x = "Hello"
y = 15
print(bool(x))
print(bool(y))
bool("abc")
bool(123)
bool(["apple", "cherry", "banana"])
#false Bool
bool(False)
bool(None)
bool(0)
bool("")
bool(())
bool([])
bool({})

#object return false or 0
class myclass():
  def __len__(self):
    return 0
myobj = myclass()
print(bool(myobj))

#function return false or 0
def myFunction() :
  return True
print(myFunction())

def myFunction() :
  return False

if myFunction():
  print("YES!")
else:
  print("NO!")

#Check datatype by bool
x = 200
print(isinstance(x, int))

