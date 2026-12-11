from time import perf_counter
import random

from src.ingestion.nypl import collect_records
from src.storage.remote import load_image


def main():
    records = collect_records(
        "data/metadata/fifth_avenue.json"
    )

    sample = random.Random(42).sample(records, 10)

    successful = 0
    failed = 0
    load_times = []
    
    for record in sample:
        print(f"Loading image: {record.image_id} from {record.image_url}")
        try:
            start = perf_counter()
            image = load_image(record.image_url)
            end = perf_counter()
            
            load_time = end - start
            load_times.append(load_time)
            successful += 1
            print(f"Image dimensions: {image.width} x {image.height}")
            image.close()
            
        except Exception as e:
            failed += 1
            print(f"Failed to load image: {e}")
    
    print(f"\nTotal images attempted: {len(sample)}")
    print(f"Successfully loaded: {successful}")
    print(f"Failed to load: {failed}")
    print(f"Success rate: {successful / len(sample) * 100:.2f}%")
    if load_times:
        print(f"Average load time: {sum(load_times) / len(load_times):.3f}s")
        print(f"Fastest load time: {min(load_times):.3f}s")
        print(f"Slowest load time: {max(load_times):.3f}s")


if __name__ == "__main__":
    main()