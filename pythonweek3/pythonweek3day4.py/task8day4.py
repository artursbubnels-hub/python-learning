import json

DEFAULTS = {
    "speed": 50,
    "unit": "mm",
    "verbose": False,
    "retries": 3
}
partial = {"speed": 80, "verbose": True}
with open("C:\\Users\\artur\\Desktop\\Python\\python-learning\\week3_data\\user_config.json", "w") as f:
    json.dump(partial, f, indent=2)
with open("C:\\Users\\artur\\Desktop\\Python\\python-learning\\week3_data\\user_config.json", "r") as f:
    user_config = json.load(f)
settings = DEFAULTS.copy()

settings.update(user_config)

print(settings)