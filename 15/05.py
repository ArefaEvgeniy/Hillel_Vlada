class Car:
    total = 0

    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        self.increment_total()

    @classmethod
    def increment_total(cls):
        cls.total += 1


car_1 = Car("Toyota", "Camry", 2020)
print(Car.total)
car_2 = Car("Honda", "Civic", 2021)
car_3 = Car("Ford", "Mustang", 2022)
print(car_1.total)


class Truck(Car):
    total = 0

    def __init__(self, make, model, year, payload_capacity):
        super().__init__(make, model, year)
        self.payload_capacity = payload_capacity


truck_1 = Truck("Ford", "F-150", 2020, 2000)
truck_2 = Truck("Chevrolet", "Silverado", 2021, 2500)
print(car_1.total)
print(truck_1.total)
