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
        
