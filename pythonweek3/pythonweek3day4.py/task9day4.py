import json
from pathlib import Path
DEFAULTS = {
    "speed": 50,
    "unit": "mm",
    "verbose": False,
    "retries": 3
}


def load_config(path):
    # Check if file exists
    if not Path(path).exists():
        return DEFAULTS.copy()

    # Try loading JSON
    try:
        with open(path, "r") as f:
            user_config = json.load(f)

    except json.JSONDecodeError:
        print("Warning: Invalid JSON file!")
        return DEFAULTS.copy()

    # Merge defaults with user settings
    settings = DEFAULTS.copy()
    settings.update(user_config)

    return settings



print(load_config("user_config.json"))