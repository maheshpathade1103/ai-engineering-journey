#An assertion checks whether a condition is true.

#If the condition is false, Python raises an AssertionError.

def calculate_total(price, quantity):
    return price * quantity


total = calculate_total(100, 3)

assert total == 300
assert total > 0
assert isinstance(total, int)

print("All assertions passed!")