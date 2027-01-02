def divide_numbers(first: float, second: float) -> float:
    try:
        result = first / second

    except ZeroDivisionError:
        print("Cannot divide by zero")
        return 0.0

    except TypeError:
        print("Both values must be numeric")
        return 0.0

    else:
        print("Division successful")
        return result

    finally:
        print("Division operation completed")


print(divide_numbers(20, 5))

print()

print(divide_numbers(20, 0))