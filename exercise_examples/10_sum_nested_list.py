# Program to calculate the sum of elements in a nested list

nested_list = [[1, 2], [3, 4], [5, 6]]
total_sum = 0

for sublist in nested_list:
    for number in sublist:
        total_sum += number

print("Sum of all numbers in the nested list:", total_sum)
