import json
from logging import config
DEFAULTS = {
    "speed": 50,
    "unit": "mm",
    "verbose": False,
    "retries": 3
}
with open ('C:\\Users\\artur\\Desktop\\Python\\python-learning\\week3_data\\config.json', 'w') as f:
    json.dump(DEFAULTS, f, indent=2)
with open('C:\\Users\\artur\\Desktop\\Python\\python-learning\\week3_data\\config.json', "r") as f:
    config = json.load(f)
for key, value in config.items():
    print(f"{key} = {value}")