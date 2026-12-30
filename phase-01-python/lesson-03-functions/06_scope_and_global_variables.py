
# ==========================================
# SCOPE AND GLOBAL VARIABLES
# ==========================================

# 1. Local scope

def calculate():

    result = 100

    print("Local result:", result)


calculate()

# print(result)  # NameError


# 2. Global scope

company = "Coforge"


def display_company():

    print("Company:", company)


display_company()


# 3. Global variable modification

counter = 0


def increment():

    global counter

    counter += 1


increment()
increment()
increment()

print("\nGlobal counter:", counter)


# 4. Local variable with same name as global

message = "Global message"


def display_message():

    message = "Local message"

    print("Inside function:", message)


display_message()

print("Outside function:", message)


# 5. Enclosing scope

def outer():

    message = "Outer function"

    def inner():

        print("Inner function:", message)

    inner()


outer()


# 6. nonlocal keyword

def outer_function():

    count = 0

    def inner_function():

        nonlocal count

        count += 1

    inner_function()
    inner_function()
    inner_function()

    print("\nEnclosing count:", count)


outer_function()


# 7. LEGB lookup example

value = "Global"


def outer_scope():

    value = "Enclosing"

    def inner_scope():

        value = "Local"

        print("Current value:", value)

    inner_scope()


outer_scope()


# 8. Avoid unnecessary global state

def calculate_total(price, quantity):

    return price * quantity


total = calculate_total(100, 5)

print("\nTotal:", total)
