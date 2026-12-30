
# ==========================================
# FUNCTION RETURN VALUES
# ==========================================

# 1. Function without explicit return

def greet():
    print("Hello, Mahesh")


result = greet()

print("Returned value:", result)
# None


# 2. Function returning a value

def add(a, b):
    return a + b


result = add(10, 20)

print("Addition:", result)


# 3. Return vs print

def calculate_sum_print(a, b):
    print(a + b)


def calculate_sum_return(a, b):
    return a + b


print("\nUsing print:")
result = calculate_sum_print(10, 20)
print("Result:", result)


print("\nUsing return:")
result = calculate_sum_return(10, 20)
print("Result:", result)


# 4. Returning multiple values

def calculate(a, b):

    addition = a + b
    subtraction = a - b
    multiplication = a * b

    return addition, subtraction, multiplication


result = calculate(10, 5)

print("\nMultiple return values:", result)


# 5. Unpacking returned values

addition, subtraction, multiplication = calculate(10, 5)

print("Addition:", addition)
print("Subtraction:", subtraction)
print("Multiplication:", multiplication)


# 6. Early return

def divide(a, b):

    if b == 0:
        return "Division by zero is not allowed"

    return a / b


print("\nDivision:", divide(10, 2))
print("Division:", divide(10, 0))


# 7. Returning a list

def get_even_numbers(numbers):

    result = []

    for number in numbers:

        if number % 2 == 0:
            result.append(number)

    return result


values = [1, 2, 3, 4, 5, 6]

print("\nEven numbers:", get_even_numbers(values))


# 8. Returning a dictionary

def get_employee():

    return {
        "id": 101,
        "name": "Mahesh",
        "role": "Developer"
    }


employee = get_employee()

print("\nEmployee:", employee)


# 9. Returning a Boolean

def is_adult(age):
    return age >= 18


print("\nIs adult:", is_adult(25))
print("Is adult:", is_adult(15))


# 10. Returning from conditional branches

def get_grade(marks):

    if marks >= 90:
        return "A"

    elif marks >= 75:
        return "B"

    elif marks >= 60:
        return "C"

    else:
        return "Needs Improvement"


print("\nGrade:", get_grade(85))
