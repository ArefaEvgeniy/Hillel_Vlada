from abc import ABC, abstractmethod


class Animal(ABC):
    tail = True
    legs = 4

    @abstractmethod
    def say(self):
        pass

    def go(self):
        print("step")


class Dog(Animal):
    def say(self):
        print("Woof!")

    def bark(self):
        print("bark")


class Cat(Animal):

    def say(self):
        print("Miay")


obj_1 = Dog()
obj_2 = Cat()

print(obj_1.legs)
print(obj_2.legs)
obj_2.go()
obj_2.say()
