from abc import ABC, abstractmethod
from math import pi

class Shape (ABC):
    def __init__ (self, color):
        self.color = color
    def describe(self):
        return ("A", self.color, "shape.")
    @abstractmethod
    def area(self):
        pass
    @abstractmethod
    def perimeter(self):
        pass

class Circle(Shape):
    def __init__ (self, color, radius):
        super().__init__ (color)
        self.radius = radius
    def area(self):
        return pi * self.radius * self.radius
    def perimeter(self):
       return 2 * pi * self.radius
       
class Rectangle(Shape):
    def __init__ (self, color, width, height):
        super().__init__ (color)
        self.width = width
        self.height = height
    def area(self):
        return self.width * self.height
    def perimeter(self):
        return 2 * (self.width + self.height)

class Triangle(Shape):
    def __init__(self, color, base, height, side_1, side_2):
        super().__init__(color)
        self.base = base
        self.height = height
        self.side_1 = side_1
        self.side_2 = side_2
    def area(self):
        return 0.5 * self.base * self.height
    def perimeter(self):
        return self.base + self.side_1 + self.side_2
    
class ShapeRegistry:
    _instance = None 

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.logs = [] 
        return cls._instance

class CombinedShapes(Shape):
    def __init__ (self):
        super().__init__(None)
        self.shapes = []
    def get_color(self):
        if len(self.shapes)== 0:
            return None
        else:
            largest_shape = self.shapes[0]
            for shape in self.shapes:
                if shape.area() > largest_shape.area():
                    largest_shape = shape
            return largest_shape.color
                
    def add_shape(self, shape):
        self.shapes.append(shape)
    def remove_shape(self, shape):
        self.shapes.remove(shape)
    def area(self):
        return sum(shape.area() for shape in self.shapes)
    def perimeter(self):
        return sum(shape.perimeter() for shape in self.shapes)
    def create_name(self):
        if len(self.shapes) == 3 and all(isinstance(shape, Circle) for shape in self.shapes):
            return "Snowman"
        elif len(self.shapes) == 2:
            if (any(isinstance(shape, Rectangle) for shape in self.shapes) and (any(isinstance(shape, Triangle) for shape in self.shapes))):
                return "House"
        return None


s1 = ShapeRegistry()
s2 = ShapeRegistry()
print(s1 is s2)



circle = Circle ("red", 4)
rectangle = Rectangle ("blue", 5, 7)
triangle = Triangle ("pink", 5, 4, 2, 2)
combined = CombinedShapes()

print(f"Circle's area is {circle.area():.3g}")
print(f"Circle's perimeter is {circle.perimeter():.3g}")
print(f"Rectangle's area is {rectangle.area():.3g}")
print(f"Rectangle's perimeter is {rectangle.perimeter():.3g}")
print(f"Triangle's area is {triangle.area():.3g}")
print(f"Triangle's perimeter is {triangle.perimeter():.3g}")

combined.add_shape(circle)
combined.add_shape(rectangle)
combined.add_shape(triangle)

print(f"The color of the combined shape is {combined.get_color()}")
print(f"The area of the combined shape is {combined.area():.3g}")
print(f"The perimeter of the combined shape is {combined.perimeter():.3g}")
print(f"The name of the the combined shape is {combined.create_name()}")
      
combined.remove_shape(circle)

print(f"The color of the combined shape is {combined.get_color()}")
print(f"The area of the combined shape is {combined.area():.3g}")
print(f"The perimeter of the combined shape is {combined.perimeter():.3g}")
print(f"The name of the the combined shape is {combined.create_name()}")
