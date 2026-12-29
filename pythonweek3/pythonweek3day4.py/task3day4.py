import json
robot={
  "name": "arm01",
  "joints": 6,
  "online": True
}
with open("C:\\Users\\artur\\Desktop\\Python\\python-learning\\robot.json", "w") as f:
    json.dump(robot, f, indent=2)
with open("C:\\Users\\artur\\Desktop\\Python\\python-learning\\robot.json", "r") as r:
    notrobot=json.load(r)
print(robot)
print(notrobot==robot) 
