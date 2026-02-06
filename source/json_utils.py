import json

from pathlib import Path

FILE = Path("training_results.json")

def read_values() -> tuple[float, float]:
    if not FILE.exists():
        return 0, 0
    with open(FILE, "r") as f:
        data = json.load(f)
        theta0 = data.get("theta0", 0)
        theta1 = data.get("theta1", 0)
        return theta0, theta1

def write_values(data):
    with open(FILE, "w") as f:
        json.dump(data, f)
