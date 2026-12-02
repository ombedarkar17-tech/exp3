#Simpl inheritance 2
from unicodedata import name


class Animal:
    def __init__(self, getName , getNumberOfLegs):
        self.name = getName
        self.numberOfLegs = getNumberOfLegs

class Dog(Animal):
    def __init__(self, getName, getNumberOfLegs, ):
        super().__init__(getName, getNumberOfLegs)

    def getName(self):
        return self.name
    def getNumberOfLegs(self):
        return self.numberOfLegs
        

c1 = Dog("alex", 4)
print("Dog Name:", c1.getName())
print("Number of Legs:", c1.getNumberOfLegs())