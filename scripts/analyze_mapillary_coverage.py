from src.ingestion.nypl import collect_records
from src.ingestion.mapillary import fetch_metadata, parse_feature
from src.matching.geo import generate_bbox
from src.matching.candidates import find_candidates


def main():
    historical_records = collect_records(
        "data/metadata/fifth_avenue.json"
    )

    indices = [0, 10, 20, 30, 40, 50, 60, 70]
    radius_m = 50
    limit = 500

    for index in indices:
        query = historical_records[index]

        bbox = generate_bbox(
            query.latitude,
            query.longitude,
            radius_m
        )

        features = fetch_metadata(bbox, limit=limit)

        records = [
            parse_feature(feature)
            for feature in features
            if feature.get("is_pano") is False
        ]

        candidates = find_candidates(
            query, records, radius_m=radius_m
        )

        print(f"\nHistorical image: {query.image_id}")
        print(f"Description: {query.description}")
        print(f"API results: {len(features)}")
        print(f"Non-panoramic images: {len(records)}")
        print(f"Within radius: {len(candidates)}")
        print(f"Reached API limit: {len(features) >= limit}")


if __name__ == "__main__":
    main()