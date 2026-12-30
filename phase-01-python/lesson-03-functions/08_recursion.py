
# ==========================================
# PYTHON RECURSION
# ==========================================

# 1. Basic recursion

def countdown(number):

    if number == 0:
        print("Done")
        return

    print(number)

    countdown(number - 1)


print("Countdown:")
countdown(5)


# 2. Factorial using recursion

def factorial(number):

    if number < 0:
        raise ValueError("Factorial is not defined for negative integers")

    if number == 0:
        return 1

    return number * factorial(number - 1)


print("\nFactorial:", factorial(5))


# 3. Factorial using iteration

def factorial_iterative(number):

    if number < 0:
        raise ValueError("Number cannot be negative")

    result = 1

    for value in range(1, number + 1):
        result *= value

    return result


print("Iterative factorial:", factorial_iterative(5))


# 4. Fibonacci using recursion

def fibonacci(number):

    if number < 0:
        raise ValueError("Number cannot be negative")

    if number <= 1:
        return number

    return fibonacci(number - 1) + fibonacci(number - 2)


print("\nFibonacci:", fibonacci(6))


# 5. Fibonacci using iteration

def fibonacci_iterative(number):

    if number < 0:
        raise ValueError("Number cannot be negative")

    first = 0
    second = 1

    for _ in range(number):

        first, second = second, first + second

    return first


print("Iterative Fibonacci:", fibonacci_iterative(6))


# 6. Sum of digits using recursion

def sum_of_digits(number):

    number = abs(number)

    if number < 10:
        return number

    return number % 10 + sum_of_digits(number // 10)


print("\nSum of digits:", sum_of_digits(12345))


# 7. Reverse a string using recursion

def reverse_string(text):

    if len(text) <= 1:
        return text

    return reverse_string(text[1:]) + text[0]


print("\nReversed:", reverse_string("Python"))


# 8. Recursion complexity reference

"""
Factorial:
Time: O(n)
Auxiliary space: O(n)

Naive Fibonacci:
Time: O(2^n) approximately
Auxiliary space: O(n)

Iterative Fibonacci:
Time: O(n)
Auxiliary space: O(1)
"""
