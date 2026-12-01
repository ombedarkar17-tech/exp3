class shape:
    def claclculate_area(self):
        pass
    def claclculate_perimeter(self):
        pass

class circle(shape):
    def __init__(self, radius):
        self.radius = radius

    def claclculate_area(self):
        return 3.14 * self.radius * self.radius

    def claclculate_perimeter(self):
        return 2 * 3.14 * self.radius


s = circle(5)
print("Area of circle is:", s.claclculate_area())
print("Perimeter of circle is:", s.claclculate_perimeter())
