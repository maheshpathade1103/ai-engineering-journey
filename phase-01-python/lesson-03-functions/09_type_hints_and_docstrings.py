
# ==========================================
# TYPE HINTS AND DOCSTRINGS
# ==========================================

from typing import Optional


# 1. Basic type hints

def add(a: int, b: int) -> int:
    return a + b


print("Addition:", add(10, 20))


# 2. Float type hints

def calculate_area(length: float, width: float) -> float:
    return length * width


print("Area:", calculate_area(10.5, 5.2))


# 3. String type hints

def greet(name: str) -> str:
    return f"Hello, {name}!"


print(greet("Mahesh"))


# 4. Boolean return type

def is_even(number: int) -> bool:
    return number % 2 == 0


print("Is even:", is_even(10))


# 5. List type hints

def calculate_total(numbers: list[int]) -> int:
    return sum(numbers)


print("Total:", calculate_total([10, 20, 30]))


# 6. Dictionary type hints

def get_employee() -> dict[str, str]:
    return {
        "name": "Mahesh",
        "role": "Developer"
    }


print("Employee:", get_employee())


# 7. Optional values

def find_user(user_id: int) -> Optional[str]:

    users = {
        101: "Mahesh",
        102: "Nisha"
    }

    return users.get(user_id)


print("Found:", find_user(101))
print("Missing:", find_user(999))


# 8. Docstrings

def calculate_rectangle_area(
    length: float,
    width: float
) -> float:
    """
    Calculate the area of a rectangle.

    Args:
        length: Length of the rectangle.
        width: Width of the rectangle.

    Returns:
        Area of the rectangle.
    """

    return length * width


print("\nArea:", calculate_rectangle_area(10, 5))

print("\nFunction documentation:")
print(calculate_rectangle_area.__doc__)


# 9. Input validation

def calculate_percentage(
    obtained_marks: float,
    total_marks: float
) -> float:

    if total_marks <= 0:
        raise ValueError("Total marks must be greater than zero")

    if obtained_marks < 0 or obtained_marks > total_marks:
        raise ValueError("Obtained marks are outside the valid range")

    return (obtained_marks / total_marks) * 100


print(
    "\nPercentage:",
    calculate_percentage(450, 500)
)


# 10. Type hints do not enforce runtime validation

def multiply(a: int, b: int) -> int:
    return a * b


# Python may still execute this:
print("\nType hint demonstration:", multiply("Hi", 3))

# Type hints help tools and developers.
# They do not automatically validate runtime values.
