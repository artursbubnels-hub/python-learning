import json

numbers = {1, 2, 3}
try:
    print(json.dumps(list(numbers)))
except TypeError as error:
    print("Error:", error)

result = json.dumps(list(numbers))
print(result)