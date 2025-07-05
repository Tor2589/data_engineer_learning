#Polymorphism

class car:
    def __init__(self,name,model):
        self.name = name
        self.model = model

    def move(self):
        print(f"Car - {self.name} {self.model} is moving")

class bike:
    def __init__(self,name,model):
        self.name = name
        self.model = model

    def move(self):
        print(f"Bike - {self.name} {self.model} is moving")

class plane:
    def __init__(self,name,model):
        self.name = name
        self.model = model

    def move(self):
        print(f"Plain - {self.name} {self.model} is moving")

c1 = car(name = "Maruti",model = "900")
b1 = bike(name = "Apache",model = "RTR 160 4v")
p1 = plane(name = "Airindia",model = "Boing")


for x in (c1,b1,p1):
    x.move()

#-------------------------------------------------------------


class Vehicle:
    def start(self):
        print("Starting vehicle...")

class Car(Vehicle):
    pass

class Bike(Vehicle):
    def start(self):
        print("Starting bike with kick...")

def begin_trip(vehicle_obj):
    vehicle_obj.start()

begin_trip(Car())
begin_trip(Bike())


#------------------------------------------------------------

# Parent class
class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def show_balance(self):
        print(f"{self.name}'s Balance: ₹{self.balance}")

    def calculate_interest(self):
        print("Generic bank interest - 4%")

# Child class 1
class SavingsAccount(BankAccount):
    def calculate_interest(self):             # Method override here
        print("Savings Account Interest - 6%")

# Child class 2
class CurrentAccount(BankAccount):
    def calculate_interest(self):
        print("Current Account Interest - 3%")

#Child Class 3
class GSTAccount(BankAccount):
    pass

# Create objects
acc1 = SavingsAccount("Sagar", 50000)
acc2 = CurrentAccount("Tor", 120000)
acc3 = GSTAccount("Game", 8000)

# Run
acc1.show_balance()                        # Method behaves differently for each class
acc1.calculate_interest()                  # Method behaves differently for each class

acc2.show_balance()
acc2.calculate_interest()

acc3.show_balance()
acc3.calculate_interest()











        
