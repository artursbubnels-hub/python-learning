pairs = [("servo", 12.5), ("bracket", 3.0), ("bearing", 5.75)]
sorted_pairs = sorted(pairs, key=lambda pair: pair[1], reverse=True)

print(sorted_pairs)