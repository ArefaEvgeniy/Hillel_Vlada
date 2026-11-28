class Auto(object):
    model = None
    color = None
    production_year = None

    def __init__(self, model, color, production_year):
        self.model = model
        self.color = color
        self.production_year = production_year

    def get_info(self):
        return f'Model: {self.model}, Color: {self.color}, Production Year: {self.production_year}'


auto_1 = Auto("Toyota", "Red", 2020)
# auto_1.model = "Toyota"
# auto_1.color = "Red"
# auto_1.production_year = 2020

auto_2 = Auto("Honda", "Blue", 2021)
# auto_2.model = "Honda"
# auto_2.color = "Blue"
# auto_2.production_year = 2021

print(auto_1.get_info())
print(auto_2.get_info())
print(auto_1.model)
