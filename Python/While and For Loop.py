#While Loop

i = 0
while i < 6:
    print("The current value of i is",i)
    i = i+1
else:
    print("Condition 1 is no longer true") # when the else is added it will only run when the condition becomes false

i = 0
while i < 6:
    print(i)
    i=i+1
    if i == 3:
        break                              # loop will stop when the condition is matched
else:
    print("Condition 2 is no longer true") # here else will never run bcz condition is still true but we have breaked the loop

i = 0
while i < 6:
    
    i = i+1
    if i==3:
        continue                          # when condition matches the loop will continue and skip below code so the value 3 will skip and print is below the continue 
    print(i)
else:
    print("Condition 3 is not longer true")

#For Loop

languages = ["Python","Java","C++"]
for x in languages:
    print(x)                          # print iterateable x resultant each values in one print

languages = ["Python","Java","C++"]
for x in languages:
    print(languages)                  # print whole list number of times x iterate resultant 3 times list

for x in "Sagar":
    print(x)                          # iterate over string

languages = ["Python","Java","C++"]
for x in languages:
    if x == "Java":
        break                       # Only return python as loop breaked at java
    print(x)

languages = ["Python","Java","C++"]
for x in languages:
    if x == "Java":
        continue                   # Skipped java in print as loop continued on value java
    print(x)

for x in range(5):
    print(x)

for y in range(5,10):
    print(y)

for z in range(5,20,5):
    print(z)

for a in range(5,10):
    print(a)
else:
    print("Loop finished")

for b in range(5,20):
    if b == 10:
        break
    print(b)
else:                            # loop breaked hence else block will not execute
    print("break Loop not finished")

fname = ["sagar","Tor","The Game"]
lname = ["Gupta","pedo","Changer"]

for x in fname:
    for y in lname:
        print(x,y)

for x in [1,2,3]:
    pass                       # user pass if not content / empty loop. It will not throw error
















    
