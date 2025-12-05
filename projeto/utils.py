import json
import os

def read_json(filename):
    if os.path.exists(filename):
        with open(filename,'r', encoding='utf-8') as f:
            return json.load(f)
    return[]
def save_json(filename,data):
    with open(filename, 'r', encoding='utf-8') as f: