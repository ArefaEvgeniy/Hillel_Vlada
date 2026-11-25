class Dog:
    tail = True
    legs = 4

    def say(self):
        print("Woof!")

    def bark(self):
        print("Bark!")


dog_1 = Dog()
dog_2 = Dog()

print(dog_1.tail)
print(dog_1.legs)
print(dog_2.legs)
dog_1.say()
dog_2.name = "Buddy"
dog_2.legs = 3
print("---------")
print(dog_1.legs)
print(dog_2.legs)
print(dog_2.name)

Dog.legs = 5
dog_3 = Dog()
print(dog_1.legs)
print(dog_2.legs)
print(dog_3.legs)
