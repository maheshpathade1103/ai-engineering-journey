
# ==========================================
# PYTHON FUNCTION BASICS
# ==========================================

# 1. Basic function

def greet():
    print("Hello, Mahesh!")


greet()


# 2. Function with multiple statements

def welcome():
    print("Welcome to AI Engineering")
    print("Let's learn Python functions")


welcome()


# 3. Function reuse

def display_message():
    print("Learning Python")


display_message()
display_message()
display_message()


# 4. Function with a parameter

def greet_user(name):
    print(f"Hello, {name}!")


greet_user("Mahesh")
greet_user("Nisha")


# 5. Multiple parameters

def employee_details(name, role, company):
    print(f"Name: {name}")
    print(f"Role: {role}")
    print(f"Company: {company}")


employee_details("Mahesh", "Developer", "Coforge")


# 6. Function calling another function

def calculate_sum(a, b):
    return a + b


def display_result(result):
    print("Result:", result)


answer = calculate_sum(10, 20)
display_result(answer)


# 7. Function with conditional logic

def check_even_odd(number):

    if number % 2 == 0:
        print("Even number")
    else:
        print("Odd number")


check_even_odd(10)
check_even_odd(7)


# 8. Function with a loop

def print_numbers(limit):

    for number in range(1, limit + 1):
        print(number)


print_numbers(5)


# 9. Function to calculate factorial iteratively

def factorial(number):

    result = 1

    for value in range(1, number + 1):
        result *= value

    return result


print("Factorial:", factorial(5))


# 10. Functions are objects in Python

def say_hello():
    print("Hello")


another_function = say_hello

another_function()


# 11. Passing a function as an argument

def execute_function(function):
    function()


def task():
    print("Executing task")


execute_function(task)
