a = 10
b = 5

if a < 5:
    print (a,"a is less than b")
elif a ==5:
    print(a,"a is equal to b")
else: print ("Maybe a is greater than b")

A1 = 500
B1 = 5001

if A1 > B1 : print("A1 is greater") #Short hand if
print("A1 is greater") if A1 > B1 else print("Shorthand if else") #short hand if else
print("A1 is greater") if A1 > B1 else print("A1 is  Equal") if A1==B1 else print("A1 is less")#short hand if elseif else
print("A1 is greater") if A1 > B1 else print("A1 is  Equal") if A1==B1 else print("Sagar" if A1 == 500 else "Gupta")#short hand nested if elseif else(nested)

x = 5
y = 3
z = 5

if x > y and x == z:
    print("x is greater and equal to z")
if x > y or y > z:
    print("x is greater thana y or y is greater than z")
if not x < y:
    print("x is not less than y")


