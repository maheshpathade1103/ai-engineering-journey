#for loop
for i in range(5):
    print(i)
    
#range(start, stop, step)
range(5)       # 0, 1, 2, 3, 4
range(1, 6)    # 1, 2, 3, 4, 5
range(2, 11, 2)  # 2, 4, 6, 8, 10
range(10, 0, -1) # 10, 9, ..., 1

for number in range(1, 11):
    print(number)
    
#looping over string
language = "PYTHON"

for character in language:
    print(character)
    
#while loop
count = 1

while count <= 5:
    print(count)
    count += 1