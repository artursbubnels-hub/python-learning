import math
numbers = [4, 6, 8, 10, 12]

mean = sum(numbers) / len(numbers)

variance = sum((x - mean) ** 2 for x in numbers) / len(numbers)

std_dev = variance ** 0.5

print(f"Mean: {mean}")
print(f"Variance: {variance}")
print(f"Standard Deviation: {std_dev:.2f}")