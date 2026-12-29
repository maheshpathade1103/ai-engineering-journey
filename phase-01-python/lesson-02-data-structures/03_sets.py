
# ==========================================
# PYTHON SETS
# ==========================================

# 1. Creating sets
numbers = {10, 20, 30, 10, 20}
empty_set = set()

print("Unique numbers:", numbers)
print("Empty set:", empty_set)

# 2. Adding elements
print("\n--- Adding Elements ---")

skills = {"Python", "C++"}

skills.add("FastAPI")
skills.update(["SQL", "Docker"])

print("Skills:", skills)

# 3. Removing elements
print("\n--- Removing Elements ---")

skills.remove("C++")
skills.discard("Java")

print("Updated skills:", skills)

# 4. Set operations
print("\n--- Set Operations ---")

python_users = {"A", "B", "C"}
cpp_users = {"B", "C", "D"}

# Union
print("Union:", python_users | cpp_users)

# Intersection
print("Intersection:", python_users & cpp_users)

# Difference
print("Difference:", python_users - cpp_users)

# Symmetric difference
print("Symmetric Difference:", python_users ^ cpp_users)

# 5. Membership
print("\n--- Membership ---")

supported_formats = {"pdf", "docx", "txt"}

print("PDF supported:", "pdf" in supported_formats)
print("JPG supported:", "jpg" in supported_formats)

# 6. Removing duplicates
print("\n--- Removing Duplicates ---")

document_ids = [101, 102, 103, 101, 104, 102]

unique_ids = set(document_ids)

print("Original IDs:", document_ids)
print("Unique IDs:", unique_ids)

# 7. Subset and superset
print("\n--- Subset and Superset ---")

a = {1, 2}
b = {1, 2, 3, 4}

print("Subset:", a.issubset(b))
print("Superset:", b.issuperset(a))

# 8. Set comprehension
print("\n--- Set Comprehension ---")

squares = {x ** 2 for x in range(1, 6)}

print("Squares:", squares)

# 9. Practical AI example
print("\n--- AI Engineering Example ---")

incoming_ids = [101, 102, 103, 101, 104, 102]

processed_ids = {101, 103}

new_ids = set(incoming_ids) - processed_ids

print("Already processed:", processed_ids)
print("New document IDs:", new_ids)

# 10. Complexity reference
"""
Add             O(1) average
Remove          O(1) average
Membership      O(1) average
Union           O(n + m)
Intersection    Depends on set sizes
"""
