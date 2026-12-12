import matplotlib.pyplot as plt

from src.ingestion.mapillary import get_image_url
from src.storage.remote import load_image


def main():
    source_id = "292628342515010"
    image_url = get_image_url(source_id)
    with load_image(image_url) as image:
        plt.imshow(image)
        plt.axis("off")
        plt.show()


if __name__ == "__main__":
    main()