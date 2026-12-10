import json
import os

DATA_FILE = "/Users/andy/runs.json"


def load_runs():
    if not os.path.exists(DATA_FILE):
        return []
    f = open(DATA_FILE)
    runs = json.load(f)
    return runs


def save_runs(runs):
    f = open(DATA_FILE, "w")
    json.dump(runs, f)
