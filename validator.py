import json
import os

with open("config.json") as f:
    data = json.load(f)

env = os.environ.get("DEPLOY_ENV", "staging")
assert env in data["allowed_envs"]
print("Validated target environment:", env)
