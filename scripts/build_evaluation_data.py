import random
from pathlib import Path
import pandas as pd

from src.ingestion.nypl import collect_records
from src.matching.search import search_modern_images


def main():
    csv_dir = Path("data/evaluation")
    csv_dir.mkdir(parents=True, exist_ok=True)

    if any((csv_dir / filename).exists() for filename in ["queries.csv", "candidates.csv", "labels.csv"]):
        raise FileExistsError("Evaluation dataset already exists.")

    historical_records = collect_records(
        "data/metadata/fifth_avenue.json"
    )

    indices = [0, 20, 30, 50, 60]
    rng = random.Random(42)

    query_rows = []
    candidate_rows = []
    label_rows = []

    for index in indices:
        query = historical_records[index]

        print(f"\nProcessing historical image: {query.image_id}")

        matches = search_modern_images(
            query,
            radius_m=50,
            limit=1000,
            top_k=1000
        )
        
        query_rows.append(vars(query))

        for rank, candidate in enumerate(matches, start=1):
            candidate_rows.append({
                "query_image_id": query.image_id,
                "candidate_image_id": candidate.record.image_id,
                "source_id": candidate.record.source_id,
                "source_url": candidate.record.source_url,
                "latitude": candidate.record.latitude,
                "longitude": candidate.record.longitude,
                "heading": candidate.record.heading,
                "capture_year": candidate.record.capture_year,
                "creator": candidate.record.creator,
                "credit": candidate.record.credit,
                "license": candidate.record.license,
                "distance_m": candidate.distance_m,
                "heading_difference": candidate.heading_difference,
                "geo_score": candidate.score,
                "geo_rank": rank
            })

        top_candidates = matches[:10]
        remaining_candidates = matches[10:]
        random_candidates = rng.sample(remaining_candidates, min(10, len(remaining_candidates)))
        
        sampled_candidates = top_candidates + random_candidates

        for candidate in sampled_candidates:
            label_rows.append({
                "query_image_id": query.image_id,
                "candidate_image_id": candidate.record.image_id,
                "relevance": None,
                "notes": ""
            })

        print(f"Total candidates: {len(matches)}")
        print(f"Candidates selected for review: {len(sampled_candidates)}")

    pd.DataFrame(query_rows).to_csv(
        csv_dir / "queries.csv", index=False
    )

    pd.DataFrame(candidate_rows).to_csv(
        csv_dir / "candidates.csv", index=False
    )

    pd.DataFrame(label_rows).to_csv(
        csv_dir / "labels.csv", index=False
    )

    print("\n---- Evaluation dataset complete ----")
    print(f"Historical queries: {len(query_rows)}")
    print(f"Total candidate pairs: {len(candidate_rows)}")
    print(f"Candidates for manual review: {len(label_rows)}")
    print(f"Output directory: {csv_dir}")


if __name__ == "__main__":
    main()