import json
from pathlib import Path



config={
    "model": "resnet18",
    "epochs": 20,
    "batch_size": 64,
    "learning_rate": 0.001
}


with open("config.json", "w") as f:
    json.dump(config, f, indent=4)


with open("config.json", "r") as f:
    config=json.load(f)
print(config)

results={"acc":0.9,"loss":0.1}

try:
    with open("results.json", "w") as f:
        json.dump(results, f, indent=4)
except Exception as e :
    print(f"error saving results:{e}")    