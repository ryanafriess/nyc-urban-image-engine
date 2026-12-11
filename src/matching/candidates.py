from src.schema import ImageRecord, MatchCandidate
from src.matching.geo import haversine_distance, heading_difference


def find_candidates(query: ImageRecord, records: list[ImageRecord], radius_m: float = 50) -> list[MatchCandidate]:
    """Find photographs within a radius of the query photograph."""
    
    if radius_m <= 0:
        raise ValueError("Radius must be a positive number.")
    if query.latitude is None or query.longitude is None:
        raise ValueError("Query photograph must have coordinates.")
    
    candidates = []
    for record in records:
        if record.latitude is None or record.longitude is None:
            continue  # Skip records without coordinates
        if record.image_id == query.image_id:
            continue  # Skip the query photograph itself
        
        distance = haversine_distance(query.latitude, query.longitude, record.latitude, record.longitude)
        if distance > radius_m:
            continue  # Skip photographs outside the radius
        
        heading_diff = None
        if query.heading is not None and record.heading is not None:
            heading_diff = heading_difference(query.heading, record.heading)
        
        candidates.append(MatchCandidate(record=record, distance_m=distance, heading_difference=heading_diff))

    return sorted(candidates, key=lambda c: c.distance_m)