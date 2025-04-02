# Program to create a list of even numbers from 1 to 20

even_numbers = []

for number in range(1, 21):
    if number % 2 == 0:
        even_numbers.append(number)

print("Even numbers from 1 to 20:", even_numbers)
