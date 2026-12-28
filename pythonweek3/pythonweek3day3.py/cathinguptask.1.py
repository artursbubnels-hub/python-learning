import math
import statistics
numbers = [12, 5, 8, 21, 17, 9, 14]
numbers.sort()
print(numbers)
print(sum(numbers))
print(len(numbers))

total = 0
count = 0

for num in numbers:
  total += num
  count += 1

mean = total / count

print(mean)


print(statistics.median(numbers))