# String Formatter

x = "This is a normal string"
y = 32
z = 10

a = (f"This is combined string taking value from x and y as {x} and {y}")
print(a)

b = (f"y plus z is {y+z}")
print(b)

c = (f"the float value of y will be {y:.1f}")  #To display value in decimal 1 means one decimal 2 means two decimal and so on
print(c)

d = f"It is very {'Expensive' if y >20 else 'Cheap'}"
print(d)

e = f"{x.upper()}"
print(e)

def myconverter(x):
  return x * 0.3048

f = f"The plane is flying at a {myconverter(30000)} meter altitude"   # we can call a function also in formatter string
print(f)

price = 59000
g = f"The price is {price:,} dollars"
print(g)

h = "The price is {} dollars"
print(h.format(price))

quantity = 3
itemno = 567
myorder = "I want {} pieces of item number {} for {:.2f} dollars."
print(myorder.format(quantity, itemno, price))

age = 24
name = "Sagar"
txt = "Mys name is {1}. {1} is {0} years old."    # Take index from print execution
print(txt.format(age, name))

bike = "I have a bike {bikename}, it is a {model}."
print(bike.format(bikename = "TVS", model = "Apache RTR 160 4V"))

























