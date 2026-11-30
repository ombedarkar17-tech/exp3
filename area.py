class AreaOfCircle:

    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius


obj = AreaOfCircle(3)

obj_radius = obj.radius
print("Radius:", obj_radius)

print("Area of circle:", obj.area())