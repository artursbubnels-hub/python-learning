import json
from pathlib import Path
runs_file = Path("C:/Users/artur/Desktop/Python/python-learning/pythonweek3/runs.json")

if runs_file.exists():
    with open(runs_file, "r") as f:
        data = json.load(f)
else:
    data = {"runs": 0, "last_values": []}