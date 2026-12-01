class Vehicle:
    def __init__(self, brand, year):
        self.brand = brand
        self.year = year

    def info(self):
        return f"{self.year} {self.brand}"



class Car(Vehicle):
    def __init__(self, brand, year, doors):
        
        super().__init__(brand, year)
        self.doors = doors

    def info(self):
        return f"{super().info()} ({self.doors}-door car)"



my_car = Car("Toyota", 2024, 4)
print(my_car.info()) 


print(issubclass(Car, Vehicle))  