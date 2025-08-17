#principles of Object oriented programming
# inheritance
# It allows one class (called a subclass or child class) to inherit properties and behaviors 
# #(methods and attributes) from another class (called a superclass or parent class). 
# It promotes code reuse, modularity, and extensibility.
class Animal:
    def __init__(self,name):
        self.name = name
        self.is_alive = True

    def eat(self):
        print(f"{self.name} is eating")

    def sleep(self):
        print(f"{self.name} is sleeping")

    
class Rabbit(Animal):
    pass
    
class Mouse(Animal):
    pass
    
rabbit = Rabbit("Tory")

mouse = Mouse("Jiji")

print(rabbit.name)
print(rabbit.is_alive)
rabbit.eat()


#  polymorphism - more than one form
#  Different objects can use the same method name, but behave differently
class Animal:
    def make_sound(self):
        print("Animal makes a sound")

class Dog(Animal):
    def make_sound(self):
        print("Dog barks")

class Cat(Animal):
    def make_sound(self):
        print("Cat meows")

animals = [Dog(), Cat()]

for animal in animals:
    animal.make_sound()

# abstruction
# Show only what’s important. Hide the messy details
class Vehicle:
    def start_engine(self):
        raise NotImplementedError("Subclasses must implement this method")

class Car(Vehicle):
    def start_engine(self):
        print("Car engine started with a key.")

class Motorcycle(Vehicle):
    def start_engine(self):
        print("Motorcycle engine started with a button.")

my_car = Car()
my_bike = Motorcycle()

my_car.start_engine()       # Output: Car engine started with a key.
my_bike.start_engine()

# encapsulation
# Keep the data safe inside a box, and only let people use it the right way
class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance  # Private variable

    def deposit(self, amount):
        self.__balance += amount

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
        else:
            print("Insufficient funds")

    def get_balance(self):
        return self.__balance

#with examples briefly  discuss the following;
# a for loop
# an if condition
# an if else condition
# a function
# a function invocation
# a function difinition
# a parameter/parameters
# a parameter list
# an argument/arguments
# passing an argument
# a return statement/function
# what is a module
# what is a package
# an import statement