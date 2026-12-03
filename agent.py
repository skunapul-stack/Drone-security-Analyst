
from datetime import datetime

from database import (
    initialize_database,
    save_telemetry,
    save_observation,
    save_alert
)

from telemetry import generate_telemetry
from video_processor import extract_frames
from vision_analyzer import analyze_image
from alerts import analyze_security_event


def process_video(video_path, interval=5):
    """
    Complete drone security analysis pipeline:
    Video -> Frames -> Moondream -> Telemetry -> SQLite -> Alerts
    """

    initialize_database()

    print("\nStarting Drone Security Analysis...")

    # Extract frames from video
    frames = extract_frames(
        video_path,
        interval=interval
    )

    # Get sample drone telemetry
    telemetry_records = generate_telemetry()

    results = []

    for index, image_path in enumerate(frames):

        print(f"\nAnalyzing Frame {index + 1}...")

        # Get telemetry for this frame
        if index < len(telemetry_records):
            record = telemetry_records[index].copy()
        else:
            record = {
                "frame_id": index + 1,
                "timestamp": datetime.now().strftime(
                    "%Y-%m-%d %H:%M:%S"
                ),
                "location": "Unknown",
                "altitude": None
            }

        # Store telemetry
        save_telemetry(record)

        # Analyse image using Moondream
        description = analyze_image(image_path)

        # Generate security alerts
        if description.startswith(("Error:", "Ollama error:")):
            alerts = []
            event_type = "Analysis Error"
        else:
            alerts = analyze_security_event(
                description,
                record["timestamp"]
            )

            event_type = (
                alerts[0]["alert_type"]
                if alerts else "Normal"
            )

        # Save AI observation in SQLite
        save_observation(
            record["frame_id"],
            image_path,
            description,
            event_type
        )

        results.append({
            "frame_id": record["frame_id"],
            "timestamp": record["timestamp"],
            "location": record["location"],
            "altitude": record["altitude"],
            "image_path": image_path,
            "description": description,
            "event_type": event_type,
            "alerts": alerts
        })

        print("Description:", description)
        print("Event:", event_type)

        for alert in alerts:
            print("SECURITY ALERT:", alert["message"])

    print("\nDrone Security Analysis Completed!")

    return results


if __name__ == "__main__":

    video = input(
        "Enter drone video path: "
    ).strip().strip('"')

    try:
        process_video(video)

    except Exception as error:
        print("Processing error:", error)
