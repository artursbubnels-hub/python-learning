parts = ["servo", "bracket", "bearing"]
prices = [12.5, 3.0, 5.75]
print("Parts and Prices:")
for part, price in zip(parts, prices):
    print(f"{part} costs ${price:.2f}")