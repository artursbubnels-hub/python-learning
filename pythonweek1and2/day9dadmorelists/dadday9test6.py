grid = [[1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]]
print(grid[1][2])
print(grid[2])
total = 0

for row in grid:
    for number in row:
        total += number

print("Sum:", total)