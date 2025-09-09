import json

def load_rules():
    with open("rules.json") as f:
        return json.load(f)["required_fields"]

def validate(text):
    required = load_rules()
    missing = [f for f in required if f.lower() not in text.lower()]
    score = (len(required) - len(missing)) / len(required) * 100
    return score, missing
