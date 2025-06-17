    #Functions

def myfunction():
    print("First Function")

myfunction()

def name_function(fname,lname):            #fname and lname are the parameter, they act as a plaecholder for values enterd at the time of execution
    print(fname,lname,"is entered name")

name_function("Sagar","Gupta")             #"sagar" and "gupta" are the arguments. If a function is defined with 2 parameter we cannot call it less or more argument

def loopfunction(name):                    #looping in def function
    for x in name:
        print(x)

loopfunction("Sagar")

def arbitaryfun(*arg):                 # we use arbitary function when we dont know the number of argument going to pass in function call this function store as tuples
    for x in arg:
        print(x)

arbitaryfun("1","5","sagar","gupta")

def arbitarykeywordfun(**akrg):        # we use arbitary function when we dont know the number of keyword argument going to pass in function call it collect as dictonary
    for key,value in akrg.items():
        print(f"\n{key}:{value}")    #added /f this is string literatl to pass variable in print statement

arbitarykeywordfun(anum="10",bnum="50",cstr="test1",dstr="test2")


def profile(*skills, **details):
    print("\nSkills:")
    for skill in skills:
        print("-", skill)
    
    print("\nDetails:")
    for key, value in details.items():
        print(f"{key}: {value}")

profile("Python", "Selenium", name="Sagar", role="QA") #combination of arbitary and arbitary keyword

def order1 (last,first):
    print(first,last)

order1("Sagar","Gupta") #Here in this example order not matter it will print as written in print statement
order1(last="Gupta",first="Sagar") #to fix above issue we can also send arguments with key = value format this way order of argument not matter


def mycountry(country = "INDIA", mob="+91"): #we cannnot call func without argument if parameter is defined to overcome this we can use default value
    print(country,mob)

mycountry() #if  we call function without argument it use default value given at parameter
mycountry("CHINA","+73")
mycountry(mob="+911")
mycountry("Japan")


def my_function(x):
  value = 5 * x
  print(value)
  return x #function return a value so we can use it in function call print

my_function(3)  # print which is written in function
print(my_function(3)) # print which is written in function also print which is returened by function

def emptyfunction():
    pass   #function cannot be empty if we add one we can bypass error by adding pass

emptyfunction()

def positionalargument(x,/):
    print(x)

positionalargument("Sagar") # here we cannot write this like x="sagar" bcz / indicate positional argument

def keywordargument(*,x):
    print(x)

keywordargument(x="Sagar") # here we cannot write this like "sagar" bcz * indicate keyword argument

def my_function(a, b, /, *, c, d):  #argument before the / , are positional-only, and any argument after the *, are keyword-only
  print(a + b + c + d)

my_function(5, 6, c = 7, d = 8)



        


