#Dictnoaries - Ordred, Changeable, Duplicates Key are not allowed
#if added duplicates python will take latest added duplicate key

dict1 = {"First Name" : "Sagar",
        "Last Name" : "Sagar",
        "Age" : 24,
        "IsDisable" : False,
        "Colour" : ["RED","BLUE","PURPLE"]
        }  #Define dict
print(dict1)
print(len(dict1))
print(dict1["First Name"])  #get value by key
x = dict1["First Name"]
print(x)                    # get value by key and store in var
x = dict1.get("Age")
print(x)                  #get value by key and store in var
x = dict1.keys()
print(x)               # get keys of dict
x = dict1.values()
print(x)               #get values of dict
x = dict1.items()      
print(x)            #get each item in a dictionary, as tuples in a list

dict1 = dict(name = "Sagar", age = 24, country = "India") #Dictonary Constructor
print(dict1)
dict1 ["mob"] = 91 #adding new
print(dict1)
dict1 ["name"] = "Gupta" #update existing value
print(dict1)
dict1.update({"NewCounry":"USA"}) #update or add both key and value
print(dict1)
dict1.pop("name") # remove ony key value
print(dict1)
dict1.popitem() # remove last inserted key value
print(dict1)
del dict1["age"] # delete specified key value
print(dict1)
dict1.clear() # clear all key value
print(dict1)
del dict1 # delete whole dict

thisdict =	{
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
for x in thisdict:          #iterate over keys
  print(x)

for x in thisdict.keys():   #iterate over keys
  print(x)

for x in thisdict:          #iterate over values
    print(thisdict[x])      

for x in thisdict.values(): #iterate over values
  print(x)

for x, y in thisdict.items():#iterate over both key and value and return both
  print(x, y)

for x in thisdict.items(): #iterate over both key and value and return both in tuples format
  print(x)

newdict = thisdict.copy() #copy
print(newdict)

dictv2 = dict(newdict) #copy by useing the built-in function dict().
print(dictv2) 

newdict = {
"bikes":{"nongear":"access","gear":"apache","superbike":"310"},"cars":{"withgear":"MINI","withoutgear":"tesla"}}
print(newdict)  #nested dictinoaries
print(newdict["bikes"])  #accessing nested dict
print(newdict["bikes"]["gear"]) #accessing nested dict

for x, y in newdict.items(): #loop for nested dictionary
  print(x)
  for z in y:
    print(z + ':', y[z])







