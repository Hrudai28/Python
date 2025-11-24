# 1. Create an abstract class with abstract and non-abstract methods. 
from abc import ABC     #abstarct method
class Polygon(ABC):
    def noofsides(self):
        pass
    def displayMessage(self):
        print("Iam a Polygon. Each subclass defines its nukber of sides.\n")
class Triangle(Polygon):
    def noofsides(self):
        print("Triangle: I have 3 sides")
    def shapeType(self):
        print("Triangle is a 3-sided polygon.\n")
class Quadrilateral(Polygon):
    def noofsides(self):
        print("Quadrilateral: I have 4 sides")
    def shapeType(self):
        print("Quadrilateral is a 4-sided polygon.\n")
class Pentagon(Polygon):
    def noofsides(self):
        print("Pentagon: I have 5 sides")
    def shapeType(self):
        print("Pentagon is a 5-sided polygon.\n")
class Hexagon(Polygon):
    def noofsides(self):
        print("Hexagon: I have 6 sides")
    def shapeType(self):
        print("Hexagon is a 6-sided polygon.\n")
if __name__ == "__main__":
    tri = Triangle()
    print("Accessing non-abstract method from abstract class:")
    tri.displayMessage()          # Non-abstract method from Polygon
    print("Calling abstract method:")
    tri.noofsides()               # Abstract method implemented in Triangle
    print("Calling subclass non-abstract method:")
    tri.shapeType()               # Subclass method
    quad = Quadrilateral()
    quad.displayMessage()
    quad.noofsides()
    quad.shapeType()
    penta = Pentagon()
    penta.displayMessage()
    penta.noofsides()
    penta.shapeType()
    hexa= Hexagon()
    hexa.displayMessage()
    hexa.noofsides()
    hexa.shapeType()