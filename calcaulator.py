class Calculator:
    def __init__(self, first_no, second_no):
        self.first_no = first_no
        self.second_no = second_no

    def addition(self):
        return self.first_no + self.second_no

    def subtraction(self):
        return self.first_no - self.second_no

    def multiplication(self):
        return self.first_no * self.second_no

    def division(self):
        if self.second_no == 0:
            return "Cannot divide by zero"
        return self.first_no / self.second_no


c = Calculator(10, 5)
print("Addition is:", c.addition())
print("Subtraction is:", c.subtraction())
print("Multiplication is:", c.multiplication())
print("Division is:", c.division())