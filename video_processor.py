
import cv2
from pathlib import Path


def extract_frames(video_path, output_dir="data/frames", interval=5):
    """
    Extract frames from a drone video.

    interval = extract one frame every 5 seconds.
    """

    video_path = Path(video_path)
    output_dir = Path(output_dir)

    if not video_path.exists():
        raise FileNotFoundError(f"Video not found: {video_path}")

    output_dir.mkdir(parents=True, exist_ok=True)

    cap = cv2.VideoCapture(str(video_path))

    if not cap.isOpened():
        raise ValueError("Unable to open video file.")

    fps = cap.get(cv2.CAP_PROP_FPS)

    if fps <= 0:
        cap.release()
        raise ValueError("Invalid video FPS.")

    frame_interval = int(fps * interval)
    frames = []
    frame_number = 0
    saved_count = 0

    while True:
        success, frame = cap.read()

        if not success:
            break

        if frame_number % frame_interval == 0:
            image_path = output_dir / f"frame_{saved_count + 1}.jpg"

            cv2.imwrite(str(image_path), frame)

            frames.append(str(image_path))
            saved_count += 1

        frame_number += 1

    cap.release()

    print(f"Extracted {saved_count} frames successfully.")

    return frames
