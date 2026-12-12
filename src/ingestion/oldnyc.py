import json
from pathlib import Path
from typing import Any

from src.schema import ImageRecord


def load_metadata(path: str | Path) -> list[dict[str, Any]]:
    """Load OldNYC photograph metadata."""

    with Path(path).open(encoding="utf-8") as f:
        metadata = json.load(f)

    photos = metadata["photos"]

    if isinstance(photos, dict):
        return list(photos.values())

    if isinstance(photos, list):
        return photos

    raise ValueError("Unexpected OldNYC metadata structure.")


def extract_capture_year(feature: dict[str, Any]) -> int | None:
    years = feature.get("years") or []

    valid_years = {int(year) for year in years if str(year).isdigit() and len(str(year)) == 4 and 1826 <= int(year) <= 2000}
    if len(valid_years) == 1:
        return next(iter(valid_years))

    date = str(feature.get("date") or "").strip()
    if not valid_years and date.isdigit() and len(date) == 4:
        year = int(date)
        if 1826 <= year <= 2000:
            return year

    return None


def parse_feature(feature: dict[str, Any]) -> ImageRecord:
    """Convert OldNYC metadata into an ImageRecord."""

    source_id = str(feature["photo_id"])
    image_id = f"oldnyc_{source_id}"

    source_url = feature["nypl_url"]
    image_url = feature.get("image_url")

    location = feature.get("location") or {}
    latitude = location.get("lat")
    longitude = location.get("lon")

    location_type = (
        "geocoded_location"
        if latitude is not None and longitude is not None
        else "unknown"
    )

    capture_year = extract_capture_year(feature)
    description = feature.get("title")

    return ImageRecord(
        image_id=image_id,
        source_id=source_id,
        source="OldNYC",
        source_url=source_url,
        image_url=image_url,
        is_historical=True,
        latitude=latitude,
        longitude=longitude,
        location_type=location_type,
        capture_year=capture_year,
        heading=None,
        distance_m=None,
        field_of_view=None,
        description=description,
        license=None,
        credit="New York Public Library via OldNYC",
        creator=None
    )


def collect_records(path: str | Path) -> list[ImageRecord]:
    """Collect standardized OldNYC image records."""

    features = load_metadata(path)
    return [parse_feature(feature) for feature in features]