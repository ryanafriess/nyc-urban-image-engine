from src.schema import ImageRecord, MatchCandidate
from src.ingestion.mapillary import collect_records
from src.matching.geo import generate_bbox
from src.matching.candidates import find_candidates
from src.matching.ranking import rank_candidates


def search_modern_images(
    query: ImageRecord,
    radius_m: float = 50,
    limit: int = 100,
    top_k: int = 5,
    distance_weight: float = 0.6,
    heading_weight: float = 0.4
) -> list[MatchCandidate]:
    """Find the highest-ranked modern photographs for a query image."""

    if query.latitude is None or query.longitude is None:
        raise ValueError("Query photograph must have coordinates.")
    
    bounding_box = generate_bbox(query.latitude, query.longitude, radius_m)
    records = collect_records(bounding_box, limit=limit)
    
    candidates = find_candidates(query, records, radius_m=radius_m)
    ranked_candidates = rank_candidates(
        candidates,
        radius_m=radius_m,
        distance_weight=distance_weight,
        heading_weight=heading_weight
    )
    return ranked_candidates[:top_k]
    