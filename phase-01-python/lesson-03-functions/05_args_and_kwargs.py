
# ==========================================
# *ARGS AND **KWARGS
# ==========================================

# 1. *args - Variable positional arguments

def calculate_sum(*args):

    print("Arguments:", args)
    print("Type:", type(args))

    total = 0

    for number in args:
        total += number

    return total


print("Sum:", calculate_sum(10, 20))
print("Sum:", calculate_sum(10, 20, 30))
print("Sum:", calculate_sum(10, 20, 30, 40))


# 2. **kwargs - Variable keyword arguments

def display_details(**kwargs):

    print("\nArguments:", kwargs)
    print("Type:", type(kwargs))

    for key, value in kwargs.items():
        print(f"{key}: {value}")


display_details(
    name="Mahesh",
    role="Developer",
    company="Coforge"
)


# 3. Combining normal parameters, *args and **kwargs

def process_request(user_id, *args, **kwargs):

    print("\nUser ID:", user_id)
    print("Extra positional arguments:", args)
    print("Extra keyword arguments:", kwargs)


process_request(
    101,
    "Python",
    "FastAPI",
    role="Developer",
    active=True
)


# 4. Unpacking a list using *

def add(a, b, c):

    return a + b + c


numbers = [10, 20, 30]

print("\nList unpacking:", add(*numbers))


# 5. Unpacking a tuple

values = (5, 10, 15)

print("Tuple unpacking:", add(*values))


# 6. Unpacking a dictionary using **

def create_employee(name, role, department):

    return {
        "name": name,
        "role": role,
        "department": department
    }


employee_data = {
    "name": "Mahesh",
    "role": "Developer",
    "department": "Engineering"
}

print("\nDictionary unpacking:")
print(create_employee(**employee_data))


# 7. Combining unpacked arguments

def display(a, b, c, d):

    print(a, b, c, d)


first = [10, 20]
second = [30, 40]

display(*first, *second)


# 8. Practical configuration example

def configure_model(**settings):

    default_settings = {
        "model": "gpt-example",
        "temperature": 0.7,
        "max_tokens": 500
    }

    default_settings.update(settings)

    return default_settings


config = configure_model(
    temperature=0.2,
    max_tokens=1000
)

print("\nModel configuration:")
print(config)
