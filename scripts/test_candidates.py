from src.ingestion.nypl import (collect_records as collect_historical)
from src.ingestion.mapillary import (collect_records as collect_modern)
from src.matching.geo import generate_bbox
from src.matching.candidates import find_candidates


def main():
    historical_records = collect_historical(
        "data/metadata/fifth_avenue.json"
    )

    query = historical_records[0]
    radius = 50

    bbox = generate_bbox(query.latitude, query.longitude, radius)
    modern_records = collect_modern(bbox, limit=100)

    candidates = find_candidates(query, modern_records, radius_m=radius)

    print("Historical image:", query.image_id)
    print("Historical heading:", query.heading)
    print("Modern records retrieved:", len(modern_records))
    print("Candidates within radius:", len(candidates))

    for candidate in candidates[:10]:
        print(
            candidate.record.image_id,
            f"Distance: {candidate.distance_m:.2f}m",
            f"Heading difference: {candidate.heading_difference}"
        )


if __name__ == "__main__":
    main()