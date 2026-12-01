#Multilevel inheritance 1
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