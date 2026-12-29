
# ==========================================
# MUTABILITY AND COPYING
# ==========================================

import copy

# 1. Mutable objects

numbers = [10, 20, 30]
numbers.append(40)

print("Mutable list:", numbers)

# 2. Immutable objects

name = "Python"

# Strings cannot be modified in place.
# name[0] = "J"

name = "J" + name[1:]

print("New string:", name)

# 3. Reference assignment

a = [10, 20, 30]
b = a

b.append(40)

print("\nReference assignment:")
print("A:", a)
print("B:", b)

print("Same object:", a is b)

# 4. Shallow copy

a = [10, 20, 30]
b = a.copy()

b.append(40)

print("\nShallow copy:")
print("A:", a)
print("B:", b)

print("Same object:", a is b)

# 5. Shallow copy with nested lists

original = [[1, 2], [3, 4]]

shallow = original.copy()

original[0].append(99)

print("\nNested shallow copy:")
print("Original:", original)
print("Shallow:", shallow)

# 6. Deep copy

original = [[1, 2], [3, 4]]

deep = copy.deepcopy(original)

original[0].append(99)

print("\nDeep copy:")
print("Original:", original)
print("Deep:", deep)

# 7. Identity vs equality

a = [1, 2, 3]
b = [1, 2, 3]
c = a

print("\nEquality:", a == b)
print("Identity:", a is b)
print("Same reference:", a is c)
