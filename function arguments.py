
# args -> variable length arguments(*args)
# kargs -> keyword variable length arguments(**kargs)

# def add(num1, *args):
#     print("num1:", num1)
#     print("args:", args)

# add(5, 10, 15, 20, 25)  # Function call without print

# def add(*nums):
#     result = 0
#     for i in nums:
#         result = result + i
#     print(result)

# add(5, 10, 15, 20, 25)  # Function call without print

#learning kargs

def student(name, **data):
    print("Name:", name)
    print("Data:", data)
    for i,j in data.items():
        print(i,j)

student("Bibek", age=20, city="Kathmandu", phone=1234567890)