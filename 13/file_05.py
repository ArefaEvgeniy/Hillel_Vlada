class Point(object):

    def __init__(self, x=0, y=0):
        self.x = x
        self.y = y

    def __str__(self):
        return f"Point: x={self.x}, y={self.y}"

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    def __add__(self, other):
        if isinstance(other, Point):
            x = self.x + other.x
            y = self.y + other.y
            return Point(x, y)
        else:
            None

    def summa(self):
        return self.x + self.y


if __name__ == "__main__":
    obj_1 = Point()
    obj_2 = Point(3, 4)
    obj_3 = Point(0, 0)
    obj_4 = Point(1, 2)

    print(obj_1)
    print(obj_2)
    print(obj_3)

    print(obj_1 == obj_3)
    print(obj_1 == obj_2)

    obj_5 = obj_2 + obj_4
    print(obj_5)
