# Problem Statement:
# Swap the numbers with and without the 3rd Variable.

# Questions:
# - How you will create and store the value in 3rd variable?
# - How you will do it without the 3rd Variable?

number = int(input("Enter YOUR number: "))
print(number)
a = 5
b = 10
print("Before Swapping without 3rd variable: a = ", a, ", b =", b)
a = a + b
b = a - b
a = a - b
print("After Swapping without 3rd variable: a = ", a, ", b =", b)
# Swaping with 3rd variable:
# number = int(input("Enter YOUR number: "))
# print("number")
a = 5
b = 10
print("Before Swapping with 3rd variable: a = ", a, ", b =", b)
temp = a    
a = b
b = temp
print("After Swapping with 3rd variable: a = ", a, ", b =", b)

# #  QNA:
#  - You can create a 3rd variable named 'temp' to store the value temporarily.
# - You can swap without a 3rd variable by using arithmetic operations (addition and subtraction).  

