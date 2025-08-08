#a condition is a boolean expression that evaluates to True or False
# if, else, elif 
number = 10
if number > 0:
    print("number") # prints "number" if the condition is True

if number < 0:
    print("hello world")
    print("negative number") # this will not execute because the condition is False   
animals = ["rabbit", "dog", "hamster", "goat"]  

if "goat" in animals:
    print("goat")  # this will execute because "goat" is in the list

if "cat" in animals:
    print("cat is not in the list")  # this will execute because "cat" is not in the list

else:
    print("cat is not in the list")  # this will execute because "cat" is not in the list

#below, we are inputing a valuefrom the keyboard directly to the variable my_input
#NOTE: input() takes everything as strings by default
# int(input()) converts a value from a string to an input
 my_input = int(input("please input your number: ")) 
 
if my_input < 0:
    print("the number you input is negative" 
else         
    print("the number you input is positive")

if my_input % 2 == 0:
    print("the number you input is even")
else:
    print("the number you input is odd")
    
