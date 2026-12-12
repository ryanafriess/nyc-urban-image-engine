import matplotlib.pyplot as plt

from src.ingestion.nypl import collect_records
from src.matching.search import search_modern_images
from src.storage.remote import load_image


def main():
    records = collect_records(
        "data/metadata/fifth_avenue.json"
    )

    query = records[35]

    matches = search_modern_images(query, radius_m=50, limit=100, top_k=5)

    fig, axes = plt.subplots(2, 3, figsize=(16, 10))
    axes = axes.flatten()
    for ax in axes:
        ax.axis("off")

    with load_image(query.image_url) as image:
        axes[0].imshow(image)
    axes[0].set_title(f"Historical Query ({query.capture_year})")

    for i, match in enumerate(matches, start=1):
        if match.record.image_url is None:
            continue
        
        with load_image(match.record.image_url) as image:
            axes[i].imshow(image)

        axes[i].set_title(
            f"Rank {i} ({match.record.capture_year})\n"
            f"Distance: {match.distance_m:.1f}m\n"
            f"Heading difference: {match.heading_difference}\n"
            f"Score: {match.score:.3f}"
        )

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()