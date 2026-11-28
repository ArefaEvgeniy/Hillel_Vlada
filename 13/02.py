class Dog:
    tail = True
    legs = 4

    def say(self):
        print("Woof!")

    def go(self):
        print("step")

    def bark(self):
        print("bark")


class Cat(Dog):

    def say(self):
        print("Miay")

    def bark(self):
        None


obj_1 = Dog()
obj_2 = Cat()

print(obj_1.legs)
print(obj_2.legs)
obj_2.go()
obj_2.bark()
