# Functions in python

#--Format--
# def func_name(arguments):
#     "Logic"
#     pass

print("------------------------------------------------------")
# def func_name(name):
#     "Logic"
#     print("Hello ", name)
# func_name("Alice")

print("------------------------------------------------------")


# def add_numbers(num1, num2):
#     "This function adds two numbers and returns the result"
#     print(num1)
#     print(num2)
#     print(num1+num2)
# add_numbers(5, 10)  # Function call without print

def my_func(first_name = 'Bibek', last_name = 'Karn'):
    "This function prints full name"
    print(first_name + " " + last_name)

my_func()  # Function call without print