### creating the class
class MyClass:
    x = 5
### creating an object
p1 = MyClass()
print(p1.x) 

### deleting an object - del keyword
# del p1

### creating multiple objects
p2 = MyClass()
p3 = MyClass()
print(p2.x)
print(p3.x)

### pass statement:
# class Person:
#     pass

# p4 = Person()
# print(p4)

### __init__() method - like constructor
class Person:
    def __init__(self, name, age=18):
    # def __init__(myObject, name, age=18): sefl is not fixed name, it can be any name but it has to be the first parameter.
    #     myObject.name = name
    #     myObject.age = age
        self.name = name
        self.age = age
    def __str__ (self):
        return f"{self.name}, {self.age}"   

p4 = Person("sundar")
p5 = Person("Sai", 25)

print(p4.name,p4.age)
print(p5.name, p5.age)

### __str__() Method
# without str
print(p4) #<__main__.Person object at 0x0000020550B28830>

# delete method by using del keyword
## Magic Methods - are special methods whose names start and end with double underscores, like __init__() and __str__()

### Inheritance
## parent class
class Employee:
    def __init__(self, fname, lname):
        self.firstname = fname
        self.lastname = lname

    def printname(self):
        print(self.firstname, self.lastname)

emp = Employee("sundar", "Matsa")
emp.printname()  

## child class
class Student(Employee):
    def __init__(self, fname, lname, year):
        # self.firstname = fname
        # self.lastname = lname
        # Employee.__init__(self, fname, lname)
        super().__init__(fname, lname)
        self.graduationyear = year

    def printname(self):
        print(self.firstname, self.lastname)   
    # pass

stu = Student("Leela", "Sai", 2024)
stu.printname()
print(stu.graduationyear)


### polymorphism:
# ex: len()

### Encapsulation:
# you can make properties private by using a double underscore __ prefix:

class Vehicle:
    def __init__(self, model, year):
        self.__model = model
        self.__year = year # private property

    def set_model(self, model):
        self.__model = model

    def get_model(self):
        return self.__model    

    def set_year(self, year):
        self.__year = year

    def get_year(self):
        return self.__year

v1 = Vehicle("ford", 1980)
# print(v1.model)
print(v1.get_model())
print(v1.get_year())
v1.set_model("toyota")
v1.set_year("2003")
print(v1.get_model())
print(v1.get_year()) 


### Inner classes:

class Outer:
    def __init__(self):
        self.name = "Outer Class"

    class Inner:
        def __init__(self):
            self.name = "Inner Class"    

        def display(self):
            print("This is the inner class")

outer = Outer()
inner = outer.Inner() # outer to inner
# inner = outer.Inner(outer) # inner to outer
print(outer.name)
print(inner.name)
inner.display()
