from dataclasses import asdict
import pandas as pd
import matplotlib.pyplot as plt

from src.ingestion.nypl import collect_records


def main():
    records = collect_records(
        "data/metadata/fifth_avenue.json"
    )
    
    df = pd.DataFrame(
        [asdict(record) for record in records]
    )

    print("Total records:", len(df))
    print(df.head())
    
    print("\nPhotographs by year:")
    print(df["capture_year"].value_counts().sort_index())
    
    print("\nMissing values:")
    print(df.isna().sum())
    
    print("\nMissing values (%):")
    print(df.isna().mean() * 100)
    
    print("\nDuplicate image IDs:")
    print(df["image_id"].duplicated().sum())
    
    invalid_latitudes = df[
        df["latitude"].notna()
        & ~df["latitude"].between(-90, 90)
    ]
    print("\nInvalid latitudes:", len(invalid_latitudes))
    invalid_longitudes = df[
        df["longitude"].notna() 
        & ~df["longitude"].between(-180, 180)
    ]
    print("Invalid longitudes:", len(invalid_longitudes))
    
    invalid_headings = df[
        df["heading"].notna()
        & ~df["heading"].between(0, 360)
    ]
    print("\nInvalid headings:", len(invalid_headings))
    
    invalid_distances = df[
        df["distance_m"].notna()
        & (df["distance_m"] < 0)
    ]
    print("\nInvalid distances:", len(invalid_distances))
    
    print("\n ---- Validation checks complete ----  ")
    
    plt.scatter(df["longitude"], df["latitude"], alpha=0.6)
    plt.xlabel("Longitude")
    plt.ylabel("Latitude")
    plt.title("Distribution of Image Locations")
    plt.show()
    
    df.to_csv(
        "data/metadata/nypl_fifth_avenue.csv",
        index=False
    )


if __name__ == "__main__":
    main()