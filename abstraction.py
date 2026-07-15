from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass

class Circle(Shape):
    def __init__(self,radius):
        self.radius = radius

    def area(self):
        return 3.142 * self.radius ** 2
    
    def perimeter(self):
        return 2 * 3.142 * self.radius

class Square(Shape):
    def __init__(self,side):
        self.side = side

    def area(self):
        return self.side ** 2
    
    def perimeter(self):
        return 4 * self.side

class Triangle(Shape):
    def __init__(self,base,height):
        self.base = base
        self.height = height

    def area(self):
        return 0.5 * self.base * self.height
    
    def perimeter(self):
        return self.base + self.height + (self.base ** 2 + self.height ** 2) ** 0.5

circle1 = Circle(5)
print(circle1.area())
print(circle1.perimeter())

square1 = Square(4)
print(square1.area())
print(square1.perimeter())

triangle1 = Triangle(3, 4)
print(triangle1.area())
print(triangle1.perimeter())


