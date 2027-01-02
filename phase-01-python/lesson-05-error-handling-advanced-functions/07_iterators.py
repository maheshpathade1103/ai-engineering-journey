class NumberIterator:

    def __init__(self, maximum):
        self.maximum = maximum
        self.current = 1

    def __iter__(self):
        return self

    def __next__(self):

        if self.current > self.maximum:
            raise StopIteration

        value = self.current
        self.current += 1

        return value


numbers = NumberIterator(5)

for number in numbers:
    print(number)