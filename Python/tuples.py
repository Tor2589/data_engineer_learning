tuples = ("test1","test1","test2","test3",1,2,34,True,3.45,"test1")
print(tuples)
print(len(tuples))
print(tuples[2])
print(tuples.count("test1")) # check how many time the value was repeated
print(tuples.index("test2")) # to get index of value
 
#To create a tuple with only one item, you have to add a comma after the item, otherwise Python will not recognize it as a tuple.
onetuplesdiff = ("test")
print(onetuplesdiff) #not a tuple
 
onetuples = ("test",)
print(onetuples)
 
toupleconstructor = tuple(("a",'v','b'))
print(toupleconstructor) #defining value inside () = tuple((values))
 
#Since tubles are immuteable we can convert the tuple into a list, change the list, and convert the list back into a tuple
thistuple = ("A","B","C","D")
thislist = list(thistuple)
print(thislist)
thislist.append("E")
thislist.insert(1,"AA")
thislist[0]='0A'
print(thislist)
thistuple =tuple(thislist)
print(thistuple)
#del thistuple
 
#unpacking of tuple
newtuple = ("A","B","C")
print(newtuple)
(A,B,C) = newtuple
print(A)
print(B)
print(C)
 
testunpack = ("A1", "A2", "A3", "A4", "A5")
(B1, B2, *B3) = testunpack
print(B1)
print(B2)
print(B3)
 
#join tuple
fruits = ("apple", "banana", "cherry")
mytuple = fruits * 2
print(mytuple)
 
fruits = ("apple",0, "banana", "cherry")
names = (1,2,"A",3)
last = fruits+names
print(last)
 
tuples = ("test1","test1","test2","test3","test1")  # get index of value when condition matches
#[print(x.index(x)) for x in tuples if "test1" == x]
i=0
for x in tuples:
if x=="test1":
print(i)
i = i+1
