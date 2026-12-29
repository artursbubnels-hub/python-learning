import json
state = {
    "device": "arm01",
    "joints": [
        {"name": "shoulder", "angle": 45},
        {"name": "elbow", "angle": 90},
        {"name": "wrist", "angle": 0},
    ],
    "battery": {"volts": 11.4, "percent": 68},
    "log": ["power on", "calibrate", "move"],
}
with open('C:\\Users\\artur\\Desktop\\Python\\python-learning\\state.json', 'w') as file:
    json.dump(state, file, indent=2)
with open('C:\\Users\\artur\\Desktop\\Python\\python-learning\\state.json', 'r') as file:
    loaded_state = json.load(file)

print(loaded_state["joints"][1]["angle"])
print(len(loaded_state["log"]))
print(loaded_state == state)