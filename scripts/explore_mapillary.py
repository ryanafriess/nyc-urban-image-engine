import os
import json
import requests
from dotenv import load_dotenv


def main():
    load_dotenv()
    token = os.environ["MAPILLARY_ACCESS_TOKEN"]

    response = requests.get(
        "https://graph.mapillary.com/images",
        headers={
            "Authorization": f"OAuth {token}"
        },
        params={
            "fields": (
                "id,"
                "computed_geometry,"
                "computed_compass_angle,"
                "captured_at,"
                "thumb_1024_url,"
                "is_pano,"
                "creator"
            ),
            "bbox": "-73.9970,40.7315,-73.9955,40.7330",
            "limit": 10
        },
        timeout=30
    )

    response.raise_for_status()

    data = response.json()
    print(json.dumps(data, indent=4))


if __name__ == "__main__":
    main()