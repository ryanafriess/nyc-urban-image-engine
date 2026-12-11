from dataclasses import dataclass


@dataclass
class ImageRecord:
    image_id: str
    source_id: str
    source: str
    source_url: str
    image_url: str | None
    is_historical: bool
    latitude: float | None = None
    longitude: float | None = None
    location_type: str = "unknown"
    capture_year: int | None = None
    heading: float | None = None
    distance_m: float | None = None
    field_of_view: float | None = None
    description: str | None = None
    license: str | None = None
    credit: str | None = None
    creator: str | None = None
    
@dataclass
class MatchCandidate:
    record: ImageRecord
    distance_m: float # Distance in meters between the candidate and the query cameras
    heading_difference: float | None
    score: float | None = None  # Overall score for ranking candidates