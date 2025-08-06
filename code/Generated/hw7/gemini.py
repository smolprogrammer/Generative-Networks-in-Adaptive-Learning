# 1 
class Animal:
    def __init__(self, name):
        self.name = name

    def make_sound(self):
        raise NotImplementedError

class Person(Animal):
    # TODO: Add a call to the superclass constructor
    pass

    def make_sound(self):
        return "Hello!"

# Testing
person = Person("Peter")
print(person.name)  # Peter
print(person.make_sound())  # Hello!

# 2 
from math import pi

class GeometricShape:
    def __init__(self):
        pass

    # Abstract method
    def calculate_perimeter(self):
        raise NotImplementedError

class Circle(GeometricShape):
    def __init__(self, radius):
        super().__init__()
        self.radius = radius

    def calculate_perimeter(self):
        return 2 * pi * self.radius

class Square(GeometricShape):
    def __init__(self, side):
        super().__init__()
        self.side = side

    def calculate_perimeter(self):
        return 4 * self.side

# Testing
circle = Circle(5)
print(circle.calculate_perimeter())  # 31.41592653589793

square = Square(4)
print(square.calculate_perimeter())  # 16

# 3
class Employee:
    def __init__(self, name, position):
        self.name = name
        self.position = position

    def __str__(self):
        return f"{self.name} ({self.position})"

class Person(Employee):
    # TODO: Add a call to the superclass constructor
    def __init__(self, name, position):
        super().__init__(name, position)

    def __str__(self):
        # TODO: Rewrite the __str__ method
        return super().__str__()

# Testing
person = Person("Peter", "software engineer")
print(person)  # Peter (software engineer)
