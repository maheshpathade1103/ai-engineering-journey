
# ==========================================
# PARAMETERS AND ARGUMENTS
# ==========================================

# 1. Positional arguments

def employee(name, role):
    print(name, role)


employee("Mahesh", "Developer")


# 2. Multiple positional arguments

def calculate_total(price, quantity):
    return price * quantity


print(calculate_total(100, 5))


# 3. Keyword arguments

def display_employee(name, role, department):
    print(name, role, department)


display_employee(
    name="Mahesh",
    role="Developer",
    department="Engineering"
)


# 4. Keyword arguments in a different order

display_employee(
    department="Engineering",
    name="Mahesh",
    role="Developer"
)


# 5. Mixing positional and keyword arguments

def create_user(user_id, name, active):
    print(user_id, name, active)


create_user(101, name="Mahesh", active=True)


# 6. Invalid argument order examples

# This is invalid:
# create_user(user_id=101, "Mahesh", True)

# Positional arguments must come before keyword arguments.


# 7. Passing expressions as arguments

def calculate_square(number):
    return number ** 2


result = calculate_square(5 + 5)

print("Square:", result)


# 8. Passing the result of another function

def add(a, b):
    return a + b


def multiply(number, factor):
    return number * factor


result = multiply(add(10, 20), 2)

print("Final result:", result)


# 9. Passing a list as an argument

def display_skills(skills):

    for skill in skills:
        print(skill)


my_skills = ["C#", "Python", "SQL", "FastAPI"]

display_skills(my_skills)


# 10. Passing a dictionary as an argument

def display_user(user):
    print("Name:", user["name"])
    print("Role:", user["role"])


employee = {
    "name": "Mahesh",
    "role": "Software Developer"
}

display_user(employee)
