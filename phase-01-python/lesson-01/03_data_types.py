#Whole numbers, positive or negative, with arbitrary precision (subject to available memory).
age = 25
temperature = -10
population = 1000000

#Numbers represented using floating-point arithmetic.
price = 99.95
pi = 3.14159

#Numbers with real and imaginary components.
z = 3 + 4j
print(z.real)  # 3.0
print(z.imag)  # 4.0


#We may expect 0.3 but will get 
print(0.1 + 0.2) #0.30000000000000004
#Most decimal fractions cannot be represented exactly in binary floating-point. This is not a Python bug. It's a property of binary floating-point representation. For financial calculations, use the decimal module when exact decimal arithmetic is required.

from decimal import Decimal

result = Decimal("0.1") + Decimal("0.2")

print(result) #this give 0.3 as ans

#Multiline String
description = """
I am learning Python.
I am building AI Engineering foundations.
I will build production-grade AI systems.
"""

print(description)

#string indexing
language = "PYTHON"

print(language[0])   # P
print(language[1])   # Y
print(language[-1])  # N
print(language[-2])  # O

#Boolean
is_authenticated = True
is_admin = False

print(type(is_authenticated))