#Write a program that accepts user input from the keyboard, and the input should be a number
#If the number  is odd, print Weird
#If the number is even and in the inclusive range of 3 to 15, print Not Weird
#If the number  is even and in the inclusive range of 5  to 30, print Weird
#If the number is even and greater than 50, print Not Weird


my_network = int(input("Please enter your input:"))
if my_network % 2 != 0:
    print("Weird")
elif my_network % 2== 0 and my_network in range (3,15):
    print("Not Weird")
elif my_network % 2== 0 and my_network in range (5,30):
    print("Not Weird")
elif my_network % 2== 0 and my_network>= 50:
    print("Not weird")  


    


    