import json
from pathlib import Path
from typing import Any

from src.schema import ImageRecord


def load_metadata(path: str | Path) -> list[dict[str, Any]]:
    """Load metadata from a JSON file."""
    
    with Path(path).open(encoding="utf-8") as f:
        metadata = json.load(f)
    if not isinstance(metadata, dict) or not isinstance(metadata.get("features"), list):
        raise ValueError("Metadata JSON must contain a 'features' list")
    
    return metadata["features"]

def parse_feature(feature: dict) -> ImageRecord:
    """Parse a single feature from the metadata."""
    
    properties = feature["properties"]
    metadata = properties["data"]
    geometries = (feature.get("geometry") or {}).get("geometries", [])
    
    latitude = None
    longitude = None

    for geometry in geometries:
        if geometry.get("type") == "Point":
            longitude, latitude = geometry["coordinates"]
            break
    
    source_id=str(metadata["imageId"])
    image_id=f"nypl_{source_id}"
    heading = metadata.get("bearing")
    distance_m = metadata.get("distance")
    capture_year = properties.get("validSince")
    description = properties.get("name")
    source_url = properties["uri"]
    
    return ImageRecord(
        image_id=image_id,
        source_id=source_id,
        source="NYPL",
        source_url=source_url,
        image_url=get_image_url(source_id),
        is_historical=True,
        latitude=latitude,
        longitude=longitude,
        location_type=(
            "estimated_camera"
            if latitude is not None and longitude is not None
            else "unknown"
        ),
        capture_year=capture_year,
        heading=heading,
        distance_m=distance_m,
        description=description,
        credit="New York Public Library",
    )
    

def collect_records(path: str) -> list[ImageRecord]:
    """Collect all image records and process them into a list of ImageRecord instances."""
    features = load_metadata(path)
    return [parse_feature(feature) for feature in features]

def get_image_url(source_id: str) -> str:
    """Construct the image URL based on the source ID."""
    return f"https://images.nypl.org/index.php?id={source_id}&t=w"