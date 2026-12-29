import json
with open('C:\\Users\\artur\\Desktop\\Python\\python-learning\\keys.json', 'r') as f:
    keys = json.load(f)
print(keys)
print(keys["1"])
print(keys["2"])