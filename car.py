#Multilevel inheritance 1
"""""""""
class Vehical:
    def vahical_info(self):
        print("In parent class Vehical")

class Car(Vehical):
    def car_info(self):
        print("In child class Car")

class SportsCar(Car):
    def sports_car_info(self):
        print("In grand child class SportsCar")

s1 = SportsCar()
s1.sports_car_info()
s1.car_info()
s1.vahical_info()
"""""
class Father:
    def father_info(self):
        print("In parent class Father")

class Mother(Father):
    def mother_info(self):
        print("In child class Mother")

class Child(Mother):
    def child_info(self):
        print("In grand child class child")

s1 = Child()
s1.child_info()
s1.mother_info()
s1.father_info()