from file_05 import Point


class Circle(Point):
    def __init__(self, radius, x=0, y=0):
        super().__init__(x, y)
        self.radius = radius

    def __str__(self):
        return f"Circle: x={self.x}, y={self.y}, radius={self.radius}"


obj_1 = Circle(2, 12, -5)
print(obj_1)
print(obj_1.summa())
