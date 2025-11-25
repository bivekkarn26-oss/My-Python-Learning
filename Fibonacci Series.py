
# 1. Write a code in python which will give you a Fibonacci series to a number when you enter it.
# The Fibonacci series is a sequence of numbers where each number is the sum of the two preceding ones, usually starting with 0 and 1.
# The sequence goes like this: 0, 1, 1, 2, 3, 5, 8, 13, 21, 34, and so

# num = int(input("Enter a number: "))

# a, b = 0, 1

# print("Fibonacci series:")
# while a <= num:
#     print(a, end=" ")
#     a, b = b, a + b


# -2. How you will you deal when a user inputs ‘0’?

# To handle this properly, we can add a condition.

# num = int(input("Enter a number: "))

# if num < 0:
#     print("Please enter a positive integer.")
# elif num > 1:
#     for i in range(2,num):
#         if (num % i) == 0:
#             print(f"{num} is not a prime number")
#             print(f"{i} is the factor of {num}")
#             break
#     else:
#         print(f"{num} is a prime number")





#3. - How the user will deal when a user inputs ‘1’?

num = int(input("Enter a number: "))
if num == 1:
    print("1 is neither prime nor composite.")
elif num > 1:
    for i in range(2,num):
        if (num % i) == 0:
            print(f"{num} is not a prime number")
            print(f"{i} is the factor of {num}")
            break
    else:
        print(f"{num} is a prime number")

# - Which loops and statements do you use for the iterations?