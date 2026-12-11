import json

with open("data/metadata/fifth_avenue.json") as f:
    data = json.load(f)

features = data["features"]

print("Total photographs:", len(features))
print(json.dumps(features[0], indent=4))