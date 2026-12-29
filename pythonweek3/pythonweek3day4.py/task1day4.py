import json
robot = {"name": "arm01", "joints": 6, "online": True}
print(type(robot))
print(json.dumps(robot, indent=2))