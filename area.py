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

class Course_info:
    def __init__(self, couseName, duration, collegeName="Saraswati"):
        self.couseName = couseName
        self.duration = duration
        self.collegeName = collegeName

    def showInfo(self):
        print(f"My course is {self.couseName} of duration {self.duration} at {self.collegeName}")


c1 = Course_info("python", 5, "Saraswati")
c1.showInfo()