readings = [12, 48, 7, 33, 29, 51, 4]
largest = readings[0]

for value in readings[1:]:
    if value > largest:
        largest = value

print(largest)