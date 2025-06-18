class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def drive(self):
        print(f"{self.brand} {self.model} is driving")

    def full_name(self):
        return self.brand + " " + self.model

    def __str__(self):
        return f"Car: {self.brand} - {self.model}"

car1 = Car("BMW", "X5")
print(car1)             # ➜ Car: BMW - X5
car1.drive()            # ➜ BMW X5 is driving
print(car1.full_name()) # ➜ BMW X5

class person:    #Class
    def __init__(self,name, age): #Special Method or can be defined as constructor | it get called whenever we define object as S1 and passes the values
        self.name = name #Attributes | Attributes are variables that belong to an object So: name is a parameter, self.name becomes an attribute
        self.age = age

    def greet(self):  #Regular Method ->  every method is a function, but not every function is a method. [Function:A block of reusable code — defined using def anywhere.] [Method:A function inside a class that takes at least one parameter and is called using an object.]
        print(f"Hello i am {self.name} and my age is {self.age}")

S1 = person("Sagar",24) #Object
S1.greet()              #method calling

#why we use self ? -> Because it attaches data (attributes) to the specific object.we can name it anything rather than self only it just have to be the first one 
#Self is like this in JAVA
#Self refers to the current object that is being created or used.
#When we create an object from a class, Python automatically passes that object as the first argument to methods and by convention, we name it self.
#taking above example
#when we do -> S1 = Person("Sagar", 26)
#Python internally does this: S1 = Person("Sagar", 26)
#Here:->
#S1 is passed as self
#"Sagar" is passed as name
#26 is passed as age
#Then:->
#self.name = name  # means: p1.name = "Sagar"
#self.age = age    # means: p1.age = 26
#Left side: self.name → becomes an attribute of the object
#Right side: name → is the parameter value passed during object creation

####WITH STR####
class person:    
    def __init__(self,name, age):
        self.name = name 
        self.age = age

    def __str__(self):  
        return(f"Hello i am {self.name} and my age is {self.age} using __str__")

S1 = person("Sagar",24)
print(S1)     # <--- Calls __str__ automatically | print(S1) internally becomes print(S1.__str__())

####WITHOUT STR####
class person:
    def __init__(self,name, age):
        self.name = name
        self.age = age

    def greet(self):
        return(f"Hello i am {self.name} and my age is {self.age}")

S1 = person("Sagar",24)
s2=S1.greet()
print(s2)

#Analogy:
#Think of __str__ like a business card you get automatically when you ask someone "who are you?"
#Whereas greet() is like asking someone, “Can you please introduce yourself?” — and they choose how to respond.


#Modify Object Property
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def show_info(self):
        print(f"My name is {self.name} and I am {self.age} years old")

p1 = Person("Sagar", 24)
p1.show_info()
p1.name = "Torpedo"
p1.age = 25
p1.show_info()

# del p1.age delete property (attribute)
# del p1 delete object

#run class by defining object only. Add method in construtor (init)
class animal:
    def __init__(self,name,Type):
        self.name = name
        self.Type = Type
        self.choosenAnimal()

    def choosenAnimal(self):
        print(f"Your Enterd Animal is {self.name} and it is a {self.Type}")

A1 = animal("Alexa","Cat")
A1.choosenAnimal()



























#repr -> we will look in further process











