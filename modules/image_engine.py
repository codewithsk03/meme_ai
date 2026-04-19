import requests
from PIL import Image
from io import BytesIO
import base64

from config.settings import OPENAI_API_KEY
from utils.logger import log_error


def generate_image(topic):
    if not OPENAI_API_KEY:
        return Image.new("RGB", (512, 512), color="black")

    url = "https://api.openai.com/v1/images/generations"

    headers = {
        "Authorization": f"Bearer {OPENAI_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "gpt-image-1",
        "prompt": f"Funny meme about {topic}, expressive, exaggerated",
        "size": "512x512"
    }

    try:
        res = requests.post(url, headers=headers, json=payload, timeout=20)
        data = res.json()

        if "data" in data and "b64_json" in data["data"][0]:
            image_bytes = base64.b64decode(data["data"][0]["b64_json"])
            return Image.open(BytesIO(image_bytes))

        return Image.new("RGB", (512, 512), color="black")

    except Exception as e:
        log_error(f"Image generation failed: {e}")
        return Image.new("RGB", (512, 512), color="black")