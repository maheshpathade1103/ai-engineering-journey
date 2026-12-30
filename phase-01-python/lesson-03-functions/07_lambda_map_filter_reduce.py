
# ==========================================
# LAMBDA, MAP, FILTER AND REDUCE
# ==========================================

from functools import reduce


# 1. Normal function

def square(number):
    return number ** 2


print("Normal function:", square(5))


# 2. Lambda function

square_lambda = lambda number: number ** 2

print("Lambda:", square_lambda(5))


# 3. Lambda with multiple arguments

add = lambda a, b: a + b

print("Addition:", add(10, 20))


# 4. Sorting using lambda

employees = [
    {"name": "Mahesh", "salary": 50000},
    {"name": "Raj", "salary": 70000},
    {"name": "Nisha", "salary": 60000}
]

employees.sort(
    key=lambda employee: employee["salary"]
)

print("\nSorted employees:")

for employee in employees:
    print(employee)


# 5. map()

numbers = [1, 2, 3, 4, 5]

squares = map(
    lambda number: number ** 2,
    numbers
)

print("\nMap result:", list(squares))


# 6. map() with strings

names = ["mahesh", "nisha", "raj"]

uppercase_names = map(
    lambda name: name.upper(),
    names
)

print("Uppercase names:", list(uppercase_names))


# 7. filter()

numbers = [1, 2, 3, 4, 5, 6, 7, 8]

even_numbers = filter(
    lambda number: number % 2 == 0,
    numbers
)

print("\nEven numbers:", list(even_numbers))


# 8. filter() with dictionaries

documents = [
    {"name": "a.pdf", "status": "processed"},
    {"name": "b.pdf", "status": "failed"},
    {"name": "c.pdf", "status": "processed"}
]

processed = filter(
    lambda document: document["status"] == "processed",
    documents
)

print("Processed documents:", list(processed))


# 9. reduce()

numbers = [1, 2, 3, 4, 5]

total = reduce(
    lambda a, b: a + b,
    numbers
)

print("\nReduce sum:", total)


# 10. reduce() - multiplication

product = reduce(
    lambda a, b: a * b,
    numbers
)

print("Reduce product:", product)


# 11. Equivalent using built-in sum()

print("\nBuilt-in sum:", sum(numbers))


# 12. List comprehension alternative

squares = [number ** 2 for number in numbers]

print("Comprehension:", squares)


# 13. Practical data processing

scores = [45, 80, 92, 60, 35, 88]

passed = list(
    filter(lambda score: score >= 60, scores)
)

adjusted_scores = list(
    map(lambda score: score + 5, passed)
)

print("\nPassed scores:", passed)
print("Adjusted scores:", adjusted_scores)
