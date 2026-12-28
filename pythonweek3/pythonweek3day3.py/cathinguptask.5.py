def mean(numbers):
    return sum(numbers) / len(numbers)


def median(numbers):
    numbers = sorted(numbers)
    n = len(numbers)

    if n % 2 == 1:
        return numbers[n // 2]
    else:
        return (numbers[n // 2 - 1] + numbers[n // 2]) / 2


def mode(numbers):
    most_common = numbers[0]
    highest_count = 0

    for num in numbers:
        count = numbers.count(num)

        if count > highest_count:
            highest_count = count
            most_common = num

    if highest_count == 1:
        return "No mode"

    return most_common


def range(numbers):
    return max(numbers) - min(numbers)


def variance(numbers):
    avg = mean(numbers)
    total = 0

    for num in numbers:
        total += (num - avg) ** 2

    return total / len(numbers)


def standard_deviation(numbers):
    return variance(numbers) ** 0.5


numbers = list(map(float, input("Enter numbers separated by spaces: ").split()))

if len(numbers) > 0:
    print("Mean:", mean(numbers))
    print("Median:", median(numbers))
    print("Mode:", mode(numbers))
    print("Range:", range(numbers))
    print("Variance:", variance(numbers))
    print("Standard deviation:", standard_deviation(numbers))
else:
    print("Please enter some numbers.")
