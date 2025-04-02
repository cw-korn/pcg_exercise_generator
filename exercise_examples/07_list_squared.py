# Program to create a new list with squares of numbers from another list

numbers = [1, 2, 3, 4, 5]
squares = []

for number in numbers:
    squares.append(number ** 2)

print("Original numbers:", numbers)
print("Squared numbers:", squares)
