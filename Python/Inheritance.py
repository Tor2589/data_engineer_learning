#Inheritance

class animal:
    def __init__(self,name,Type):
        self.name = name
        self.Type = Type

    def choosenAnimal(self):
        print(f"Your Enterd Animal is {self.name} and it is a {self.Type}")

A1 = animal("Alexa","Cat")
A1.choosenAnimal()

class specie(animal):
    def __init__(self,name,Type,specieName):
        super().__init__(name,Type)
        self.specieName = specieName

    def choosenSpecie(self):
        print(f"Your choosen specie is {self.specieName}")

S1 = specie("Tirri","CAT","Persian")
S1.choosenSpecie() #here methods from both classes now printing. If we want to ignore the parent class method we can pass that class by overriding it

#Overriding to avoid calling the parent class choosenanimal function

#Inheritance

class animal:
    def __init__(self,name,Type):
        self.name = name
        self.Type = Type

    def choosenAnimal(self):
        print(f"Your Enterd Animal is {self.name} and it is a {self.Type}")

A1 = animal("Alexa","Cat")
A1.choosenAnimal()

class specie(animal):
    def __init__(self,name,Type,specieName):
        super().__init__(name,Type)
        self.specieName = specieName
        self.choosenAnimal()

    def choosenAnimal(self):
        pass

    def choosenSpecie(self):
        print(f"Your choosen specie is {self.specieName}")

S1 = specie("Tirri","CAT","Persian")
S1.choosenSpecie()
        
        
