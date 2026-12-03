
import base64
import requests
from pathlib import Path

OLLAMA_URL = "http://localhost:11434/api/generate"
VISION_MODEL = "moondream"


def analyze_image(image_path):
    """Analyse a drone camera frame using Moondream."""

    image_path = Path(image_path)

    if not image_path.exists():
        return f"Error: Image not found: {image_path}"

    with open(image_path, "rb") as image_file:
        image_data = base64.b64encode(
            image_file.read()
        ).decode("utf-8")

    prompt = """
    You are analysing a security drone camera frame.

    Describe only what is visibly present.
    Identify visible vehicles, people, objects and activities.
    Mention colours, approximate location in the scene,
    and any potentially unusual activity.

    Do not guess identities, vehicle registration numbers,
    or events that cannot be confirmed from this image.

    Give a short, clear description.
    """

    payload = {
        "model": VISION_MODEL,
        "prompt": prompt,
        "images": [image_data],
        "stream": False,
        "options": {
            "temperature": 0.1
        }
    }

    try:
        response = requests.post(
            OLLAMA_URL,
            json=payload,
            timeout=180
        )
        response.raise_for_status()

        return response.json().get(
            "response", "No description returned."
        )

    except requests.RequestException as error:
        return f"Ollama error: {error}"


if __name__ == "__main__":
    image = input("Enter image path: ").strip().strip('"')
    print("\nDrone frame analysis:")
    print(analyze_image(image))
