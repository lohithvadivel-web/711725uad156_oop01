import math
from abc import ABC, abstractmethod


class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass

    def describe(self):
        name = type(self).__name__
        area = self.area()
        perimeter = self.perimeter()

        if name == "Circle":
            return f"{name}: area {area:.2f}, perimeter {perimeter:.2f}"

        return f"{name}: area {area:g}, perimeter {perimeter:g}"


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

    def perimeter(self):
        return 2 * math.pi * self.radius


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)


def total_area(shapes):
    return sum(shape.area() for shape in shapes)


shapes = [Circle(2), Rectangle(3, 4)]

for shape in shapes:
    print(shape.describe())

print(round(total_area(shapes), 2))
