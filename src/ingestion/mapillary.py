

import os
from datetime import datetime, timezone
from typing import Any
import requests
from dotenv import load_dotenv

from src.schema import ImageRecord


def fetch_metadata(bbox: tuple[float, float, float, float], limit: int = 10) -> list[dict[str, Any]]:
    """Fetch image metadata from the Mapillary API."""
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
            "bbox": ",".join(map(str, bbox)),
            "limit": limit
        },
        timeout=30
    )

    response.raise_for_status()

    return response.json()["data"]

def parse_feature(feature: dict[str, Any]) -> ImageRecord:
    """Convert Mapillary metadata into an ImageRecord."""

    source_id = str(feature["id"])
    image_id = f"mapillary_{source_id}"
    image_url = feature.get("thumb_1024_url")
    
    geometry = feature.get("computed_geometry") or {}
    coordinates = geometry.get("coordinates") or []
    latitude = None
    longitude = None
    if len(coordinates) >= 2:
        longitude, latitude = coordinates[:2]
        
    location_type = (
        "estimated_camera"
        if latitude is not None and longitude is not None
        else "unknown"
    )
        
    heading = feature.get("computed_compass_angle")
    
    timestamp = feature.get("captured_at")
    capture_year = (
        datetime.fromtimestamp(
            timestamp / 1000,
            tz=timezone.utc
        ).year
        if timestamp is not None
        else None
    )
    
    creator_data = feature.get("creator") or {}
    creator = creator_data.get("username")
    credit = f"{creator} via Mapillary" if creator else None

    return ImageRecord(
        image_id=image_id,
        source_id=source_id,
        source="Mapillary",
        source_url=f"https://www.mapillary.com/app/?pKey={source_id}",
        image_url=image_url,
        is_historical=False,
        latitude=latitude,
        longitude=longitude,
        location_type=location_type,
        capture_year=capture_year,
        heading=heading,
        distance_m=None,
        field_of_view=None,
        description=None,
        license="CC BY-SA 4.0",
        creator=creator,
        credit=credit
    )

def collect_records(bbox: tuple[float, float, float, float], limit: int = 10) -> list[ImageRecord]:
    """Fetch and standardize Mapillary image records."""

    features = fetch_metadata(bbox, limit)

    return [
        parse_feature(feature)
        for feature in features
        if feature.get("is_pano") is False
    ]
    
def get_image_url(source_id: str) -> str:
    """Retrieve a fresh image URL using a Mapillary image ID."""

    load_dotenv()
    token = os.environ["MAPILLARY_ACCESS_TOKEN"]

    response = requests.get(
        f"https://graph.mapillary.com/{source_id}",
        headers={
            "Authorization": f"OAuth {token}"
        },
        params={
            "fields": "thumb_1024_url"
        },
        timeout=30
    )

    response.raise_for_status()
    image_url = response.json().get("thumb_1024_url")
    if not image_url:
        raise ValueError(f"No image URL found for {source_id}")

    return image_url