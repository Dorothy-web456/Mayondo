#write a python code or function that asks a user to input from the keyboard, the name, age 
#gender and the course he is offering
def collect_user_info():
    # Ask for user input
    name = input("Enter your name: ")
    age = int(input("Enter your age: "))
    gender = input("Enter your gender: ")
    course = input("Enter the course you are offering: ")

    # Display the collected information
    print("User Information:")
    print(f"Name   : {name}")
    print(f"Age    : {age}")
    print(f"Gender : {gender}")
    print(f"Course : {course}")

# Call the function
collect_user_info()


