from dataclasses import asdict
from pprint import pprint
import matplotlib.pyplot as plt

from src.ingestion.mapillary import collect_records
from src.storage.remote import load_image


def main():
    bbox = (-73.9970, 40.7315, -73.9955, 40.7330)
    records = collect_records(bbox, limit=10)
    print(f"Total records: {len(records)}")

    if not records:
        print("No records found.")
        return

    record = records[0]
    pprint(asdict(record))

    if not record.image_url:
        print("No image URL available.")
        return

    with load_image(record.image_url) as image:
        plt.imshow(image)
        plt.title(f"Mapillary - {record.capture_year}")
        plt.axis("off")
        plt.show()


if __name__ == "__main__":
    main()