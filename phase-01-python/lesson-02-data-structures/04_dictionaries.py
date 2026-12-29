
# ==========================================
# PYTHON DICTIONARIES
# ==========================================

# 1. Creating dictionaries
employee = {
    "id": 101,
    "name": "Mahesh",
    "role": "Software Developer",
    "experience": 1.5
}

print("Employee:", employee)

# 2. Accessing values
print("\n--- Accessing Values ---")

print(employee["name"])
print(employee.get("role"))

# Safe access with default
print(employee.get("department", "Not assigned"))

# 3. Adding and updating
print("\n--- Adding and Updating ---")

employee["department"] = "Engineering"
employee["experience"] = 2

print(employee)

# 4. Removing elements
print("\n--- Removing Elements ---")

removed_role = employee.pop("role")

print("Removed:", removed_role)

del employee["experience"]

print(employee)

# 5. Dictionary methods
print("\n--- Dictionary Methods ---")

employee = {
    "id": 101,
    "name": "Mahesh",
    "role": "Developer"
}

print("Keys:", employee.keys())
print("Values:", employee.values())
print("Items:", employee.items())

# 6. Iterating
print("\n--- Iterating ---")

for key in employee:
    print(key)

for value in employee.values():
    print(value)

for key, value in employee.items():
    print(key, ":", value)

# 7. Checking keys
print("\n--- Membership ---")

print("name" in employee)
print("age" in employee)

# 8. Dictionary comprehension
print("\n--- Dictionary Comprehension ---")

numbers = [1, 2, 3, 4, 5]

squares = {
    x: x ** 2
    for x in numbers
}

print(squares)

# 9. Nested dictionaries
print("\n--- Nested Dictionaries ---")

document = {
    "id": 101,
    "metadata": {
        "filename": "report.pdf",
        "format": "pdf"
    },
    "processing": {
        "status": "completed",
        "pages": 25
    }
}

print("Filename:", document["metadata"]["filename"])
print("Status:", document["processing"]["status"])

# 10. Safe nested access
print("\n--- Safe Nested Access ---")

metadata = document.get("metadata", {})
print(metadata.get("filename", "Unknown"))

# 11. Practical API response
print("\n--- API Response Example ---")

api_response = {
    "success": True,
    "data": {
        "user_id": 101,
        "name": "Mahesh"
    },
    "message": "User retrieved successfully"
}

if api_response["success"]:
    print(api_response["data"]["name"])

# 12. Complexity reference
"""
Lookup by key      O(1) average
Insert             O(1) average
Update             O(1) average
Delete             O(1) average
Membership by key  O(1) average
Iteration          O(n)
"""
