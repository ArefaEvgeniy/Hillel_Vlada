class MyClass:
    def __init__(self, value):
        self.value = value

    def display(self):
        print(f"The value is: {self.value}")

    @staticmethod
    def pifagor(x, y):
        return (x**2 + y**2)**0.5


a = MyClass(10)
print(a.pifagor(3, 4))
print(MyClass.pifagor(3, 4))
