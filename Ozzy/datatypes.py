# Datatypes are the classification of data items.
#python determines the datatype according to the value assigned to a variable.

# Different datatypes in python include:
# Numeric (integer, float, complex)
print(type(100))  # integer
print(type(100.0))  # float
print (type("100")) # string
print(type(1 + 2j))  # complex

# string (str)
name, gender,country = "dodo","female","canada"
print(type(name))  # string

# sequence (list, tuple, range)
#a list is a collection of values stored in the brackets separated by commas
my_countries = ["canada", "usa", "uk"]
fruits = ("apple", "banana", "cherry")  # tuple
numbers = [1, 2, 3, 4, 5]  # list
my_stuff = (my_countries, fruits, numbers)  # tuple of tuples
print(my_countries[0])  # access first element of list
print(fruits[1])  # access second element of tuple
print(numbers[2])  # access third element of list
print(my_stuff[2][3])  # access fourth element of third tuple in my_stuff

#another list example
numeral = [10,[20,40,[60,80,[[100,200]]]]] 
print(numeral[1][2][2][1][0])

# when indexing from right to left, use negative indexing
#tuple, identitied by a pair of parentheses
numbers2 (1,20,8,5)
print(numbers2[0])  # access first element of tuple which is 1

# mapping (dict)
#boolean (bool)
# a bolean is a datatype that can only have two values: True or False
is_active = True
is_verified = False


