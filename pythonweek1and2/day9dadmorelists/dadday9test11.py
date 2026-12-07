values = [3, 7, 3, 1, 7, 9, 1, 3]
unique_values = []
for value in values:
    if value not in unique_values:
        unique_values.append(value)
print(unique_values)