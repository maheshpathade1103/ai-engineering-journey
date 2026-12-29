
# ==========================================
# PYTHON TUPLES
# ==========================================

# 1. Creating tuples
numbers = (10, 20, 30, 40)
names = ("Mahesh", "Nisha", "Raj")
empty = ()

# Single-element tuple
single = (10,)

# Not a tuple
not_tuple = (10)

print("Numbers:", numbers)
print("Names:", names)
print("Single:", single)
print("Not tuple:", type(not_tuple))

# 2. Indexing
print("\n--- Indexing ---")

print(numbers[0])
print(numbers[-1])

# 3. Slicing
print("\n--- Slicing ---")

print(numbers[1:3])
print(numbers[::-1])

# 4. Tuple methods
print("\n--- Tuple Methods ---")

values = (10, 20, 10, 30, 10)

print("Count:", values.count(10))
print("Index:", values.index(20))

# 5. Tuple unpacking
print("\n--- Tuple Unpacking ---")

employee = (101, "Mahesh", "Developer")

employee_id, name, role = employee

print("ID:", employee_id)
print("Name:", name)
print("Role:", role)

# 6. Returning multiple values from a function
print("\n--- Multiple Return Values ---")

def get_employee():
    return 101, "Mahesh", "Developer"

employee = get_employee()

print(employee)

employee_id, name, role = get_employee()

print(employee_id, name, role)

# 7. Swapping variables
print("\n--- Swapping ---")

a = 10
b = 20

a, b = b, a

print("A:", a)
print("B:", b)

# 8. Tuple immutability
print("\n--- Immutability ---")

coordinates = (18.52, 73.85)

# This would raise TypeError:
# coordinates[0] = 20.0

print("Coordinates:", coordinates)

# 9. Tuple containing mutable objects
print("\n--- Nested Mutable Object ---")

data = ([1, 2, 3], "Python")

data[0].append(4)

print(data)

# 10. Practical example
print("\n--- Practical Example ---")

api_response = (200, "Success", True)

status_code, message, successful = api_response

if successful:
    print("API request completed:", message)
else:
    print("API request failed")

# 11. Complexity reference
"""
Index access    O(1)
Search          O(n)
Membership      O(n)
Count           O(n)
Index lookup    O(n)
"""
