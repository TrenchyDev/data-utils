import os
import json

def read_file(path):
    with open(path, "r") as f:
        return f.read()

def read_json(path):
    with open(path, "r") as f:
        return json.load(f)

def write_json(path, data):
    with open(path, "w") as f:
        json.dump(data, f, indent=2)

# updated: 269
