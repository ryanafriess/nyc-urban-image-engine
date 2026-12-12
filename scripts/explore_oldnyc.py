import json
from pathlib import Path
from pprint import pprint


def main():
    path = Path("data/metadata/oldnyc.json")
    with path.open(encoding="utf-8") as f:
        metadata = json.load(f)

    print("Top-level keys:")
    print(metadata.keys())

    photos = metadata["photos"]

    print("\nTotal photographs:", len(photos))
    print("Photos container type:", type(photos))

    if isinstance(photos, dict):
        sample = list(photos.values())[:3]
    else:
        sample = photos[:3]

    print("\nExample photographs:")

    for photo in sample:
        pprint(photo)
        print("-" * 80)


if __name__ == "__main__":
    main()