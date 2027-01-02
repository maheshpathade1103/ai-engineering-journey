def generate_numbers(maximum: int):

    current = 1

    while current <= maximum:
        yield current
        current += 1


numbers = generate_numbers(5)

print(next(numbers))
print(next(numbers))

for number in numbers:
    print(number)