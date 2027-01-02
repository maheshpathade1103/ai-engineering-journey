def calculate_average(numbers):
    total = 0

    for number in numbers:
        total += number

    average = total / len(numbers)

    return average


scores = [80, 90, 70]

print(calculate_average(scores))