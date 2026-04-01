import json

def save_baseline(baseline):
    with open("baseline.json","w") as f:
        json.dump({"gas":baseline},f)

def load_baseline():
    try:
        with open("baseline.json") as f:
            data = json.load(f)
            return data["gas"]
    except:
        return 460000

def update_baseline(old_baseline, new_gas):
    alpha = 0.001  # Lernrate
    baseline = (1-alpha)*old_baseline + alpha*new_gas
    return baseline