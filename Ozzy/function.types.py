#Types of functions
#static functions
#Dynamic function

# Categories of static functions
# User defined functins are created by a programmer
# Pre-defined functions come with a computer eg (int,type,append, print, string)

#an example of a static function
def my_func():
    num1,num2 = 20,30
    print(num1+num2)

# Example of dynamic function
# Parameter list is a number of parameters in a function
#arguements must be fullfilling to parameters
def my_func2(num1,num2): #the values in the parenthesis are called parameters
    print(num1+num2)

my_func2(200,378)#The values of the parameters are called arguements
my_func2(39,27)
my_func2(53,27)

#create dynamic functions to demostrate different arithmetic operators
def add(num1, num2):
    print(num1+num2)

add(36,23)

def subtract(num1, num2):
    print(num1 - num2)

subtract(80,20)

def multiply(num1, num2):
    print(num1 * num2)

multiply(2,34)

def divide(num1, num2):
    if num2 != 0:
        print(num1 / num2)

divide(30,3)

   
def modulus(num1, num2):
    print(num1 % num2)

modulus(7,2)

def exponent(num1, num2):
    print(num1 ** num2)

exponent(2,3)


