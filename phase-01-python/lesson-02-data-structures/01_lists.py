
# ==========================================
# PYTHON LISTS
# ==========================================

# 1. Creating lists
numbers = [10, 20, 30, 40, 50]
names = ["Mahesh", "Nisha", "Raj"]
mixed = [10, "Python", 3.14, True]
empty = []

print("Numbers:", numbers)
print("Names:", names)
print("Mixed:", mixed)

# 2. Indexing
print("\n--- Indexing ---")
print(numbers[0])
print(numbers[2])
print(numbers[-1])
print(numbers[-2])

# 3. Slicing
print("\n--- Slicing ---")
print(numbers[1:4])
print(numbers[:3])
print(numbers[2:])
print(numbers[::2])
print(numbers[::-1])

# 4. Adding elements
print("\n--- Adding Elements ---")

numbers.append(60)
print("Append:", numbers)

numbers.extend([70, 80])
print("Extend:", numbers)

numbers.insert(1, 15)
print("Insert:", numbers)

# 5. Removing elements
print("\n--- Removing Elements ---")

numbers.remove(15)
print("Remove:", numbers)

removed = numbers.pop()
print("Popped:", removed)
print("After pop:", numbers)

# 6. Searching
print("\n--- Searching ---")

print("Index of 30:", numbers.index(30))
print("Count of 20:", numbers.count(20))
print("Is 30 present?", 30 in numbers)

# 7. Sorting
print("\n--- Sorting ---")

scores = [75, 90, 65, 85, 95]

scores.sort()
print("Ascending:", scores)

scores.sort(reverse=True)
print("Descending:", scores)

# sorted() creates a new sorted list
new_scores = [50, 20, 80, 10]
sorted_scores = sorted(new_scores)

print("Original:", new_scores)
print("Sorted copy:", sorted_scores)

# 8. Other list operations
print("\n--- Other Operations ---")

a = [1, 2, 3]
b = [4, 5]

print("Concatenation:", a + b)
print("Repetition:", a * 2)
print("Length:", len(a))

# 9. List comprehension
print("\n--- List Comprehension ---")

squares = [x ** 2 for x in range(1, 6)]
print("Squares:", squares)

even_numbers = [
    x for x in range(1, 11)
    if x % 2 == 0
]

print("Even numbers:", even_numbers)

# 10. Filtering dictionaries using lists
print("\n--- Practical Example ---")

documents = [
    {"id": 101, "status": "processed"},
    {"id": 102, "status": "failed"},
    {"id": 103, "status": "processed"}
]

processed_documents = [
    doc for doc in documents
    if doc["status"] == "processed"
]

print("Processed documents:", processed_documents)

# 11. Removing duplicates while preserving order
values = [10, 20, 10, 30, 20, 40]

unique_values = list(dict.fromkeys(values))

print("Original:", values)
print("Unique:", unique_values)

# 12. Time complexity reference
"""
Index access       O(1)
Append             O(1) amortized
Search             O(n)
Membership         O(n)
Insert at start    O(n)
Delete at start    O(n)
Sorting            O(n log n)
"""
