parts = ["servo", "bracket", "bearing"]
prices = [12.5, 3.0, 5.75]
result = [f"{part}:{price}" for part, price in zip(parts, prices)]

print(result)