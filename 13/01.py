class Woman(object):
    def __init__(self, name, age, weight):
        self.name = name
        self._age = age
        self.__weight = weight

    def get_weight(self):
        if self.__weight < 50:
            return self.__weight + 10
        elif self.__weight > 70:
            return self.__weight - 10
        else:
            return self.__weight


obj_1 = Woman("Kristina", 20, 87)
print(obj_1.name)
print(obj_1._age)
print(obj_1._Woman__weight)
print(obj_1.get_weight())
