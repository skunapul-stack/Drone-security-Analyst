
from pathlib import Path

from telemetry import generate_telemetry
from vision_analyzer import analyze_image
from database import (
    initialize_database,
    save_telemetry,
    save_observation,
    get_all_frames
)


def process_single_frame(image_path):

    image_path = Path(image_path).resolve()

    if not image_path.exists():
        print("Error: Image does not exist.")
        return

    initialize_database()

    telemetry_records = generate_telemetry()
    record = telemetry_records[0]

    print("\nProcessing drone frame...")

    save_telemetry(record)

    print("Analysing image with Moondream...")

    description = analyze_image(image_path)

    if description.startswith("Ollama error:"):
        print(description)
        return

    save_observation(
        frame_id=record["frame_id"],
        image_path=str(image_path),
        description=description,
        event_type="image_observation"
    )

    print("\nFRAME PROCESSED SUCCESSFULLY")
    print("----------------------------")
    print("Frame ID:", record["frame_id"])
    print("Timestamp:", record["timestamp"])
    print("Location:", record["location"])
    print("Altitude:", record["altitude"])
    print("AI Description:", description)

    print("\nDATABASE RECORDS")

    for frame in get_all_frames():
        print(frame)


if __name__ == "__main__":

    image_path = input(
        "Enter drone image path: "
    ).strip().strip('"')

    process_single_frame(image_path)
