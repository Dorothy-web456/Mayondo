animals = ["rabbit", "dog", "cat", "hamster", "goat"]
animals.append("donkey")
print(animals)
animals.pop
print(animals)
# append() adds an item to the end of the list
# pop() removes the last item from the list
cars = []
cars.append("toyota")
#a list is mutable
#a tuple is immutable
numbers = ()
#numbers.append
animals.insert(1, "lion") # insert() adds an item at a specified index
print(animals)
# remove() removes the first occurrence of a specified item

# mapping 
# a dictionary is a collection of key-value pairs
student = {"name": "dodo", "age": "45", "location": "canada"}
# eg a key is "name" and its value is "dodo"
print(student["age"]) #45
print(student.keys())  # returns all keys in the dictionary
print(student.values())  # returns all values in the dictionary

# a set
# a set is an unordered collection of unique items, and is they use braces
student_ids = {112,114,116,116, 118, 118}
print(student_ids)  # {112, 114, 116, 118}
# a set does not allow duplicate values