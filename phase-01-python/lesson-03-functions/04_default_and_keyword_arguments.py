
# ==========================================
# DEFAULT AND KEYWORD ARGUMENTS
# ==========================================

# 1. Default arguments

def greet(name="Guest"):
    print(f"Hello, {name}!")


greet()
greet("Mahesh")


# 2. Multiple default arguments

def create_employee(name, role="Developer", company="Coforge"):

    print("Name:", name)
    print("Role:", role)
    print("Company:", company)


create_employee("Mahesh")

create_employee(
    "Nisha",
    role="Analyst"
)


# 3. Keyword arguments

def calculate_price(price, quantity, discount):

    total = price * quantity
    final_price = total - discount

    return final_price


print(
    calculate_price(
        price=100,
        quantity=5,
        discount=50
    )
)


# 4. Keyword-only arguments

def create_user(name, *, role, active=True):

    return {
        "name": name,
        "role": role,
        "active": active
    }


user = create_user(
    "Mahesh",
    role="Developer"
)

print(user)


# 5. Positional-only arguments

def calculate_area(length, width, /):

    return length * width


print(calculate_area(10, 5))

# This is invalid:
# calculate_area(length=10, width=5)


# 6. Combining positional-only and keyword-only

def create_account(user_id, /, *, username, active):

    return {
        "id": user_id,
        "username": username,
        "active": active
    }


account = create_account(
    101,
    username="mahesh",
    active=True
)

print(account)


# 7. Mutable default argument problem

def add_item_wrong(item, items=[]):

    items.append(item)

    return items


print("\nMutable default problem:")

print(add_item_wrong("Python"))
print(add_item_wrong("C++"))


# 8. Correct approach using None

def add_item(item, items=None):

    if items is None:
        items = []

    items.append(item)

    return items


print("\nCorrect approach:")

print(add_item("Python"))
print(add_item("C++"))


# 9. Default configuration example

def generate_response(
    model="gpt-example",
    temperature=0.7,
    max_tokens=500
):

    return {
        "model": model,
        "temperature": temperature,
        "max_tokens": max_tokens
    }


print("\nDefault configuration:")
print(generate_response())

print("\nCustom configuration:")
print(
    generate_response(
        model="custom-model",
        temperature=0.2,
        max_tokens=1000
    )
)
