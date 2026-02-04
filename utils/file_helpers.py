import os
import json
import csv

def read_file(path):
    if not os.path.exists(path):
        raise FileNotFoundError(f"No file at {path}")
    with open(path, "r") as f:
        return f.read()

def read_json(path):
    with open(path, "r") as f:
        return json.load(f)

def write_json(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        json.dump(data, f, indent=2)

def read_csv(path):
    with open(path, "r") as f:
        return list(csv.DictReader(f))

# updated: 431
