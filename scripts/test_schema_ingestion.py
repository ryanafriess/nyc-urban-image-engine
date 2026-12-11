from dataclasses import asdict
from pprint import pprint

from src.ingestion.nypl import collect_records


def main():
    records = collect_records(
        "data/metadata/fifth_avenue.json"
    )

    print(f"Total records: {len(records)}")
    pprint(asdict(records[0]))


if __name__ == "__main__":
    main()