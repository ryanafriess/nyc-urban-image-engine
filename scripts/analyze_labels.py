import pandas as pd


def main():
    labels = pd.read_csv("data/evaluation/labels.csv")

    print("Total pairs:", len(labels))
    print("Reviewed pairs:", labels["relevance"].notna().sum())

    print("\nLabel distribution:")
    print(labels["relevance"].value_counts().sort_index())

    print("\nLabel distribution by historical photograph:")
    print(pd.crosstab(
        labels["query_image_id"],
        labels["relevance"]
    ))

    positives = labels[labels["relevance"] >= 2]

    print("\nTotal positive matches:", len(positives))
    print("\nPositive matches per query:")
    print(positives.groupby("query_image_id").size().reindex(labels["query_image_id"].unique(), fill_value=0))

    print("\nQueries with at least one positive match:")
    print(
        f"{positives['query_image_id'].nunique()} / "
        f"{labels['query_image_id'].nunique()}"
    )

if __name__ == "__main__":
    main()