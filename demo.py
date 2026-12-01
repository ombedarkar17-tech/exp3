class person:
    dept = "gicomp"

    def __init__(self,name,age):

         self.name = name
         self.age = age

    def getAge(self):
         return self.age


p1 = person("om",10)
print("name = ",p1.name)