#A A loop is a fundamental concept in programming that lets you repeat a set of instructions multiple times—kind of like telling your computer, “Keep doing this until I say stop.”

#We are looking for even numbeers.
for number in range (10):
    if number %2 == 0:
        print(number) 



my_num = int(input("please input your range of numbers:"))
for number in range (my_num):
    if number %2 == 0:
        print(number)
#My list of loops
my_list = [10,20,30,40,50]
for number in range (my_list):
    if number %2 == 0:
        print(number)
   