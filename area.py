""""class AreaOfCircle:

    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius


obj = AreaOfCircle(3)

obj_radius = obj.radius
print("Radius:", obj_radius)

print("Area of circle:", obj.area())

"""""
"""""""""
import math


class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius * self.radius


r = float(input("Enter radius: "))
c = Circle(r)
print("Area of circle:", c.area())
"""""""""
""""""""""
class Course_info:
    def __init__(self, couseName, duration, collegeName="Saraswati"):
        self.couseName = couseName
        self.duration = duration
        self.collegeName = collegeName

    def showInfo(self):
        print(f"My course is {self.couseName} of duration {self.duration} at {self.collegeName}")


c1 = Course_info("python", 5, "Saraswati")
c1.showInfo()

c2 = Course_info("java", 8, "Saraswati")
c2.showInfo()

"""""

class bank:
    def __init__(self, ac_no, ac_bal):
        self.ac_no = ac_no
        self.ac_bal = ac_bal

    def deposite(self, amount):
        self.ac_bal += amount
        print("balance = ",self.bal)
    def get_balance(self):
        print("Current balance = ", self.ac_bal)

b1 = bank(ac_no=18945, ac_bal=30000,amount=5000)
b1.deposite(amount)
b1.get_balance()
