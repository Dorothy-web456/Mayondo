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
#Repeats a block of code multiple times.
for i in range(3):
    print("Hello")

# an if condition
#Checks if something is true, then runs code.
age = 18
if age >= 18:
    print("You're an adult")


# an if else condition
# Chooses between two options.
age = 16
if age >= 18:
    print("You're an adult")
else:
    print("You're a minor")

# a function
# A reusable block of code that performs a task.
def greet():
    print("Hi there!")

# a function invocation
# It means calling a function, it tells the function to run.
greet()

# a function difinition
#The code that creates a function.
def greet():
    print("Hi there!")

# a parameter/parameters
# Placeholders in a function for input values.
def greet(name):  # 'name' is a parameter
    print("Hi", name)

# a parameter list
# All parameters inside the parentheses.
def greet(name, age):  # 'name' and 'age' are the parameter list
    print(name, "is", age, "years old")

# an argument/arguments
#Actual values passed to a function.
greet("Alice", 25)  # "Alice" and 25 are arguments

# passing an argument
# Giving a value to a function's parameter.
def greet(name):
    print("Hello", name)

greet("Bob")  # Passing "Bob" as an argument

# a return statement/function
#Sends a value back from a function.
def add(a, b):
    return a + b

result = add(2, 3)  # result is 5

# what is a module
# A file with Python code (functions, classes) you can reuse.
# Example: math is a built-in module.
import math
print(math.sqrt(16))  # Output: 4.0

# what is a package
#A collection of modules in a folder with __init__.py.
#Example: numpy is a package with many modules for math.

# an import statement
# Brings in code from a module or package.
python
import math
