#def means difinition
# a function is a named block of code
#afunction is grouping your code and giving them identity
# a named blocked of code is a function
# we start with a def 
# it followss the same syntax of the variable names
# a function is an extendable 



def even_number():
    for number in range(10):
        if number %2 == 0:
            print(number)

def add():
    num1,num2 = 10,20
    num3 = num1+num2
    print(num3)

# creating a function mystuff
def my_stuff():
    my_num = 1
    while my_num < 3:
        print(my_num)
        my_num += 1
#we add this to call it upon so that when you print, it responds.
my_stuff() 
#this line below will not be executed because variable my_num is found in a function and it cannot be accessed.
#print(my_num)

#define functions with related names to demostrate arithmetic operators.
 

# Addition
def add_numbers():
    a,b = 3,5
    c = (a+b)
    print(c)

add_numbers()

#Subtraction
def subtract_numbers():
    a,b = 5,3
    c = (a-b)
    print(c)

subtract_numbers()

#Multiplication
def multiply_numbers():
    a,b = 4,8
    c = (a*b)
    print(c)

multiply_numbers()


# Division
def divide_numbers():
    a,b = 8,2
    c = (a/b)
    print(c)

divide_numbers()

# Modulus (remainder after diving one number by the other)
def modulus_numbers():
    a,b = 9,4
    c = (a%b)
    print(c)
   
modulus_numbers()

# Exponentiation (raises one number to the power of another)
def power_numbers():
    a,b = 2,4
    c = (a**b)
    print(c)

power_numbers()

# // Floor Division (Divides two numbers and rounds down to the nearest whole number.)
def floor_divide_numbers():
    a,b = 10,3
    c = a//b
    print(c)
        
floor_divide_numbers
#create a python script and use specific functions to demostrate different data types, a list, set, turple







    
