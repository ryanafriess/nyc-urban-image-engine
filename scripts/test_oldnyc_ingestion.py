from dataclasses import asdict
from pprint import pprint

import pandas as pd

from src.ingestion.oldnyc import collect_records


def main():
    records = collect_records(
        "data/metadata/oldnyc.json"
    )

    if not records:
        print("No records found.")
        return
    
    print("Total records:", len(records))
    print("\nExample records:")

    for record in records[:3]:
        pprint(asdict(record))
        print("-" * 80)

    df = pd.DataFrame([
        asdict(record) for record in records
    ])

    missing_summary = pd.DataFrame({
        "Missing Count": df.isna().sum(),
        "Missing Percentage": (
            df.isna().mean() * 100
        ).round(2)
    })

    print("\nMissing metadata:")
    print(missing_summary)

    print("\nDuplicate image IDs:")
    print(df["image_id"].duplicated().sum())

    invalid_latitudes = df[
        df["latitude"].notna()
        & ~df["latitude"].between(-90, 90)
    ]

    invalid_longitudes = df[
        df["longitude"].notna()
        & ~df["longitude"].between(-180, 180)
    ]

    print("\nInvalid latitudes:", len(invalid_latitudes))
    print("Invalid longitudes:", len(invalid_longitudes))

    dated_records = df[df["capture_year"].notna()].copy()
    dated_records["decade"] = (dated_records["capture_year"] // 10 * 10).astype(int)

    print("\nPhotographs by decade:")
    print(dated_records["decade"].value_counts().sort_index())

    recent_records = df[
        df["capture_year"].between(1950, 1989)
    ]

    print("\nPhotographs from 1950–1989:", len(recent_records))

    print("Percentage of total dataset:", f"{len(recent_records) / len(df) * 100:.2f}%")

    # Export standardized metadata
    df.to_csv(
        "data/metadata/oldnyc_standardized.csv",
        index=False
    )

    print("\nStandardized metadata exported.")
    print("\n---- OldNYC validation complete ----")


if __name__ == "__main__":
    main()