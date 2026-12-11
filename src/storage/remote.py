from io import BytesIO
from time import perf_counter
import requests
from PIL import Image

def load_image(url: str) -> Image.Image:
    """Retrieve a remote image directly into memory."""
    
    start = perf_counter()

    response = requests.get(url, timeout=30)
    response.raise_for_status()
    
    downloaded = perf_counter()

    with Image.open(BytesIO(response.content)) as image:
        result = image.convert("RGB")
    
    finished = perf_counter()
    
    print(f"Download: {downloaded - start:.3f}s")
    print(f"Decoding: {finished - downloaded:.3f}s")
    print(f"Total: {finished - start:.3f}s")
    print(f"Image size: {len(response.content) / 1024:.2f} KB")
    
    return result