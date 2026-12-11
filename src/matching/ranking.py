from math import isclose
from src.schema import MatchCandidate


def calculate_score(
    candidate: MatchCandidate,
    radius_m: float = 50,
    distance_weight: float = 0.6,
    heading_weight: float = 0.4
) -> float:
    """Calculate a standardized geographic matching score between 0 and 1."""
    
    if radius_m <= 0:
        raise ValueError("Radius must be a positive number.")
    if distance_weight < 0 or heading_weight < 0:
        raise ValueError("Weights must be nonnegative.")
    if not isclose(distance_weight + heading_weight, 1.0):
        raise ValueError("Weights must sum to 1.")
    
    # Normalized distance score (0 for farthest, 1 for closest)
    distance_score = max(0, 1 - (candidate.distance_m / radius_m))
    
    if candidate.heading_difference is None:
        return distance_score
    
    # Normalized heading score (0 for largest difference, 1 for smallest)
    heading_score = 1 - (candidate.heading_difference / 180)
    
    final_score = (distance_weight * distance_score) + (heading_weight * heading_score)
    
    return final_score

def rank_candidates(
    candidates: list[MatchCandidate],
    radius_m: float = 50,
    distance_weight: float = 0.6,
    heading_weight: float = 0.4
) -> list[MatchCandidate]:
    """Rank candidates by geographic matching score."""

    for candidate in candidates:
        candidate.score = calculate_score(
            candidate,
            radius_m,
            distance_weight,
            heading_weight
        )

    return sorted(
        candidates,
        key=lambda c: c.score,
        reverse=True
    )