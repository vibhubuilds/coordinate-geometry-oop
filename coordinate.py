import math

class Point:

    def __init__(self, x=0, y=0):
        self.x = x
        self.y = y

    def __str__(self):
        return f"({self.x}, {self.y})"

    def distance_from_origin(self):
        return math.sqrt(self.x**2 + self.y**2)

    def distance(self, other):
        return math.sqrt(
            (other.x-self.x)**2 +
            (other.y-self.y)**2
        )

    def midpoint(self, other):
        return Point(
            (self.x+other.x)/2,
            (self.y+other.y)/2
        )

    def slope(self, other):

        if self.x == other.x:
            return "Infinity"
        else:
            return (other.y-self.y)/(other.x-self.x)

    def line_equation(self, other):

        if self.x == other.x:
            return f"x = {self.x}"

        m = self.slope(other)

        c = self.y - m*self.x

        return f"y = {m:.2f}x + {c:.2f}"

    def quadrant(self):

        if self.x > 0 and self.y > 0:
            return "Quadrant I"

        elif self.x < 0 and self.y > 0:
            return "Quadrant II"

        elif self.x < 0 and self.y < 0:
            return "Quadrant III"

        elif self.x > 0 and self.y < 0:
            return "Quadrant IV"
        else:
            return "On Axis"

    def reflect_x(self):
        return Point(self.x, -self.y)

    def reflect_y(self):
        return Point(-self.x, self.y)

    def translate(self, dx, dy):
        return Point(
            self.x + dx,
            self.y + dy
        )

    def rotate(self, angle):

        rad = math.radians(angle)

        new_x = (
            self.x*math.cos(rad)
            - self.y*math.sin(rad)
        )

        new_y = (
            self.x*math.sin(rad)
            + self.y*math.cos(rad)
        )

        return Point(
            round(new_x, 2),
            round(new_y, 2)
        )

    def __add__(self, other):
        return Point(
            self.x + other.x,
            self.y + other.y
        )

    def __sub__(self, other):
        return Point(
            self.x - other.x,
            self.y - other.y
        )

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y


class Triangle:

    def __init__(self, p1, p2, p3):
        self.p1 = p1
        self.p2 = p2
        self.p3 = p3

    def area(self):

        area = abs(
            self.p1.x*(self.p2.y-self.p3.y)
            + self.p2.x*(self.p3.y-self.p1.y)
            + self.p3.x*(self.p1.y-self.p2.y)
        ) / 2

        return area

    def is_collinear(self):

        return self.area() == 0

class Circle:

    def __init__(self, x, y, radius):
        self.x = x          # center x-coordinate
        self.y = y          # center y-coordinate
        self.radius = radius

    def area(self):
        return math.pi * self.radius**2

    def circumference(self):
        return 2 * math.pi * self.radius

    def diameter(self):
        return 2 * self.radius

    def distance_between_centers(self, other):
        return math.sqrt(
            (other.x - self.x)**2 +
            (other.y - self.y)**2
        )

    def display(self):
        print(f"Center = ({self.x}, {self.y})")
        print(f"Radius = {self.radius}")
class Rectangle:

    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def area(self):
        return self.length * self.breadth

    def perimeter(self):
        return 2 * (self.length + self.breadth)

    def diagonal(self):
        return (self.length**2 + self.breadth**2) ** 0.5

    def display(self):
        print(f"Length = {self.length}")
        print(f"Breadth = {self.breadth}")

class Square:

    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side ** 2

    def perimeter(self):
        return 4 * self.side

    def diagonal(self):
        return (2 ** 0.5) * self.side

    def display(self):
        print(f"Side of square = {self.side}")

s1 = Square(6)
print("-------SQUARE------")
s1.display()
print("Area=", s1.area())
print("Perimeter=", s1.perimeter())
print("Diagonal =", s1.diagonal())

r1 = Rectangle(10, 5)
print("-------RECTANGLE------")
r1.display()
print("Area =", r1.area())
print("Perimeter =", r1.perimeter())
print("Diagonal =", r1.diagonal())
c1 = Circle(0, 0, 5)
c2 = Circle(6, 8, 3)
print("------CIRCLE-------")
c1.display()
print("Area of circle =", c1.area())
print("Circumference of circle =", c1.circumference())
print("Diameter of circle =", c1.diameter())
print("Distance Between Centers =",
      c1.distance_between_centers(c2))

p1 = Point(2,3)
p2 = Point(6,8)
print("-------POINT-------")
print("Point 1:", p1)
print("Point 2:", p2)

print("Distance:", p1.distance(p2))

print("Midpoint:", p1.midpoint(p2))

print("Slope:", p1.slope(p2))

print("Equation:", p1.line_equation(p2))

print("Quadrant:", p1.quadrant())

print("Reflection X:", p1.reflect_x())

print("Reflection Y:", p1.reflect_y())

print("Translated:", p1.translate(5,2))

print("Rotated 90°:", p1.rotate(90))

print("Addition:", p1+p2)

print("Subtraction:", p1-p2)

print("Equality:", p1==p2)

t = Triangle(
    Point(0,0),
    Point(4,0),
    Point(0,3)
)
print("-----TRIANGLE-------")
print("Area:", t.area())

print("Collinear:", t.is_collinear())