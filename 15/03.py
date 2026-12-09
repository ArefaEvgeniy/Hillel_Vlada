class Animal:
    tail = True
    legs = 4

    def go(self):
        print("step")


class Dog(Animal):
    def say(self):
        print("Woof!")

    def bark(self):
        print("bark")


class Dolphin(Animal):

    legs = None

    def swim(self):
        print("swimming")

    def say(self):
        print("click-click")

    def go(self):
        print("swim")


class Monster(Dog, Dolphin):
    ...


my_obj = Monster()
my_obj.bark()
my_obj.say()
my_obj.swim()
my_obj.go()

print(Monster.__mro__)
