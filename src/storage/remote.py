from io import BytesIO
import requests
from PIL import Image

def load_image(url: str) -> Image.Image:
    """Retrieve a remote image directly into memory."""

    response = requests.get(url, timeout=30)
    response.raise_for_status()

    with Image.open(BytesIO(response.content)) as image:
        return image.convert("RGB")