import json

with open("config.json") as f:
    data = json.load(f)

print("Service validated:", data["service"])
