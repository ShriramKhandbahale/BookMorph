import json
import os

def load_agent(agent_name: str):
    path = os.path.join("agents", f"{agent_name}.json")
    with open(path, "r") as f:
        return json.load(f)