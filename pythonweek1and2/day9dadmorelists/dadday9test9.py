squares = []

for n in range(1, 6):
    squares.append(n * n)

print("Using a loop:", squares)

squares_comp = [n * n for n in range(1, 6)]

print("Using list comprehension:", squares_comp)
print("Are they equal?", squares == squares_comp)