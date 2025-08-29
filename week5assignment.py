# Base class
class Computer:
    def __init__(self, brand, ram, storage):
        self.brand = brand
        self._ram = ram            # protected attribute
        self._storage = storage    # protected attribute
        self.__powered_on = False  # private attribute

    def power_on(self):
        self.__powered_on = True
        return f"{self.brand} computer is now ON."

    def power_off(self):
        self.__powered_on = False
        return f"{self.brand} computer is now OFF."

    def upgrade_ram(self, amount):
        self._ram += amount
        return f"{self.brand} RAM upgraded to {self._ram}GB."

    def describe(self):
        return f"{self.brand} computer with {self._ram}GB RAM and {self._storage}GB storage."


#   Inheritance
class Laptop(Computer):
    def __init__(self, brand, ram, storage, battery_life):
        super().__init__(brand, ram, storage)
        self.battery_life = battery_life

    def describe(self):
        base = super().describe()
        return base + f" It is a laptop with {self.battery_life} hours of battery life."

# defining objects
myComputer= Computer('Lenovo', 16, 256)
myComputer2= Computer('hp', 16, 256)
dell_laptop = Laptop("Dell", 8, 512, 10)

print(myComputer.describe())

#Question 2
# Base class
class Vehicle:
    def move(self):
        raise NotImplementedError("Subclasses must implement this method")


# Child class: Car
class Car(Vehicle):
    def move(self):
        print("Driving 🚗")


# Child class: Plane
class Plane(Vehicle):
    def move(self):
        print("Flying")


# Child class: Boat
class Boat(Vehicle):
    def move(self):
        print("Sailing")


# Example usage
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()   # Polymorphism: each object runs its own move()






