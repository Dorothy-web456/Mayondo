#please select an option;
# 1. Add number
# 2. Add a string
# 3. Exit

def user_menu():
    print("please select your desired operation")
    print("1. Enter number")
    print("2. Enter string")
    print("3. Quit")
#capture user option
# If the user option is a number, add it to the list of numbers that you created.
# If the user option is a string, add it to the list of strings.
# if the user option is quite, print out the different list of string and number to show what the user entered.
# The user should be able to continiously interact with the system unless they quit.

user_menu()   


user = 1
def menu():
    user = 1
    number_lists=[]
    string_list=[]
    while user == 1:
       choose = input("enter option(1,2,3):")
       if choose == "1":
            num = int(input("enter a number "))
            number_lists.append(num)
       elif choose == "2":
            text = input("enter string")
            string_list.append(text)
       elif choose == "3":
            print("enjoy the weekend, bye bye")
            break
       else: 
            print("invalid chouse please select 1,2,3")
            print("this is the list of numbers ", number_lists)
            print("this is your list of strings ", string_list)
menu()      

    
        



    

