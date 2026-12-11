import matplotlib.pyplot as plt

from src.ingestion.nypl import collect_records
from src.storage.remote import load_image


def main():
    records = collect_records(
        "data/metadata/fifth_avenue.json"
    )
    record = records[1]

    print("Image ID:", record.image_id)
    print("Image URL:", record.image_url)
    print("Description:", record.description)

    image = load_image(record.image_url)

    print("Image size:", image.size)
    print("Image mode:", image.mode)

    plt.imshow(image)
    plt.title(record.description)
    plt.axis("off")
    plt.show()


if __name__ == "__main__":
    main()