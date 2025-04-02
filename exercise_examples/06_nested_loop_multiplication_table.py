# Program to print a multiplication table (1 to 5)

for i in range(1, 6):
    for j in range(1, 6):
        print(f"{i} x {j} = {i * j}")
    print("-" * 15)
