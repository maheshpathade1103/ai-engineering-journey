
# ==========================================
# NESTED DATA STRUCTURES
# ==========================================

# 1. List of dictionaries

employees = [
    {
        "id": 101,
        "name": "Mahesh",
        "department": "Engineering"
    },
    {
        "id": 102,
        "name": "Nisha",
        "department": "Finance"
    },
    {
        "id": 103,
        "name": "Raj",
        "department": "Engineering"
    }
]

for employee in employees:
    print(employee["name"], employee["department"])

# 2. Filter by department

engineers = [
    employee
    for employee in employees
    if employee["department"] == "Engineering"
]

print("\nEngineers:", engineers)

# 3. Dictionary containing lists

department_employees = {
    "Engineering": ["Mahesh", "Raj"],
    "Finance": ["Nisha"]
}

print("\nEngineering team:")
print(department_employees["Engineering"])

# 4. List of chat messages

chat_history = [
    {"role": "user", "content": "Explain Python"},
    {"role": "assistant", "content": "Python is a programming language."},
    {"role": "user", "content": "Explain lists"}
]

for message in chat_history:
    print(message["role"], ":", message["content"])

# 5. Nested metadata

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

print("\nFilename:", document["metadata"]["filename"])
print("Pages:", document["processing"]["pages"])

# 6. Dictionary lookup by ID

document_lookup = {
    document["id"]: document
    for document in [
        {"id": 101, "name": "report.pdf"},
        {"id": 102, "name": "invoice.pdf"}
    ]
}

print("\nDocument 101:", document_lookup[101])
