numbers = [1, 2, 3, 4, 5, 6]

# List comprehension
squared_list = [number ** 2 for number in numbers]

# Generator expression
squared_generator = (number ** 2 for number in numbers)

print("List:", squared_list)

print("Generator values:")

for value in squared_generator:
    print(value)