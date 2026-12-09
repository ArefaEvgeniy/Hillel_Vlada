class Person:
    def __init__(self, name, surname, age):
        self.name = name
        self.surname = surname
        self.__age = age

    @property
    def full_name(self):
        return f"{self.name} {self.surname}"

    @full_name.setter
    def full_name(self, value):
        self.name, self.surname = value.split(" ")

    @property
    def age(self):
        return self.__age

    @age.setter
    def age(self, value):
        if isinstance(value, int) and 0 <= value <= 120:
            self.__age = value
        else:
            print("Age must be a non-negative integer.")


my_obj = Person("John", "Doe", 12)
print(my_obj.full_name)
my_obj.name = "Nick"

print("------")
print(my_obj.name)
print(my_obj.surname)
print(my_obj.full_name)

my_obj.full_name = "Jane Smith"
print("------")
print(my_obj.name)
print(my_obj.surname)
print(my_obj.full_name)

my_obj.age = -34
print(my_obj.age)

my_obj.age = "Nick"
print(my_obj.age)

my_obj.age = 34
print(my_obj.age)


my_obj._Person__age = 334
print(my_obj.age)
