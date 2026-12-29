
# ==========================================
# PYTHON COMPREHENSIONS
# ==========================================

# 1. Traditional list creation
squares = []

for x in range(1, 6):
    squares.append(x ** 2)

print("Traditional:", squares)

# 2. List comprehension
squares = [x ** 2 for x in range(1, 6)]

print("Comprehension:", squares)

# 3. List comprehension with condition
evens = [x for x in range(1, 11) if x % 2 == 0]

print("Even numbers:", evens)

# 4. Conditional expression
labels = [
    "Even" if x % 2 == 0 else "Odd"
    for x in range(1, 6)
]

print("Labels:", labels)

# 5. String comprehension
names = ["mahesh", "nisha", "raj"]

uppercase_names = [name.upper() for name in names]

print("Uppercase:", uppercase_names)

# 6. Dictionary comprehension
squares = {x: x ** 2 for x in range(1, 6)}

print("Dictionary:", squares)

# 7. Set comprehension
unique_lengths = {
    len(name)
    for name in ["Python", "Java", "C++", "Python"]
}

print("Unique lengths:", unique_lengths)

# 8. Nested list comprehension
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

flattened = [
    number
    for row in matrix
    for number in row
]

print("Flattened:", flattened)

# 9. Practical AI example
documents = [
    {"name": "a.pdf", "status": "processed"},
    {"name": "b.pdf", "status": "failed"},
    {"name": "c.pdf", "status": "processed"}
]

processed = [
    doc["name"]
    for doc in documents
    if doc["status"] == "processed"
]

print("Processed documents:", processed)
