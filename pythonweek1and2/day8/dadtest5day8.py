readings = [12, 48, 7, 33, 29, 51, 4]
count = 0

for reading in readings:
  if reading > 30:
    count += 1
print(count)
above_30 = []


for reading in readings:
    if reading > 30:
        above_30.append(reading)

print("Readings above 30:", above_30)