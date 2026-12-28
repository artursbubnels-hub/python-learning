
scores = [75, 82, 90, 65, 88, 92, 70, 55, 100, 78]
total = sum(scores)
average = total / len(scores)

print("Total:", total)
print("Average:", average)
import statistics

median = statistics.median(scores)

print("Median:", median)
highest = max(scores)
lowest = min(scores)

print("Highest:", highest)
print("Lowest:", lowest)
above_average = 0

for score in scores:
    if score > average:
        above_average += 1

print("Above average:", above_average)
passed = 0

for score in scores:
    if score >= 60:
        passed += 1

percentage = (passed / len(scores)) * 100

print("Passed:", passed)
print("Passing percentage:", percentage, "%")
std_dev = statistics.stdev(scores)

print("Standard deviation:", std_dev)

for score in scores:
    if score >= 90:
        grade = "A"
    elif score >= 80:
        grade = "B"
    elif score >= 70:
        grade = "C"
    elif score >= 60:
        grade = "D"
    else:
        grade = "F"

    print(score, "=", grade)

