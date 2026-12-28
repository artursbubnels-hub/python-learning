numbers = [1, 2, 2, 3, 3, 3, 4, 4,4, 4, 5, 5, 5, 5]

counts = {}


for num in numbers:
  counts[num] = counts.get(num, 0) + 1

for num, count in counts.items():
  word = "time" if count == 1 else "times"
  print(f"{num} appears {count} {word}")