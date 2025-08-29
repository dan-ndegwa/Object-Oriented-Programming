## Assignment 1: Design Your Own Class! 🏗️
# Create a class representing anything you like (a Smartphone, Book, or even a Superhero!).
# Add attributes and methods to bring the class to life!
# Use constructors to initialize each object with unique values.
# Add an inheritance layer to explore polymorphism or encapsulation.

# Base class
class Smartphone:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def describe(self):
        print(f"This is a {self.brand} {self.model}.")

# Child class
class GamingPhone(Smartphone):
    def describe(self):
        print(f"This is a gaming phone: {self.brand} {self.model}!")

# Objects
phone1 = Smartphone("Apple", "iPhone 15")
phone2 = GamingPhone("Asus", "ROG Phone 7")

phone1.describe()
phone2.describe()



## Activity 2: Polymorphism Challenge! 🎭
# Create a program that includes animals or vehicles with the same action (like move()). 
# However, make each class define move() differently (for example, Car.move() prints "Driving" 🚗, while Plane.move() prints "Flying" ✈️).

# Base class
class Vehicle:
    def move(self):
        pass

# Child classes
class Car(Vehicle):
    def move(self):
        print("Driving")

class Plane(Vehicle):
    def move(self):
        print("Flying")

# Using them
vehicles = [Car(), Plane()]

for v in vehicles:
    v.move()
