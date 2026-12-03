
from datetime import datetime


def generate_telemetry():
    """Generate sample drone telemetry records."""

    telemetry_data = [
        {
            "frame_id": 1,
            "timestamp": "2026-12-01 11:58:00",
            "location": "Main Gate",
            "altitude": 15
        },
        {
            "frame_id": 2,
            "timestamp": "2026-12-01 12:00:00",
            "location": "Garage",
            "altitude": 18
        },
        {
            "frame_id": 3,
            "timestamp": "2026-12-01 12:05:00",
            "location": "Parking Area",
            "altitude": 20
        },
        {
            "frame_id": 4,
            "timestamp": "2026-12-02 00:01:00",
            "location": "Main Gate",
            "altitude": 12
        }
    ]

    return telemetry_data


if __name__ == "__main__":

    records = generate_telemetry()

    print("DRONE TELEMETRY RECORDS")
    print("----------------------")

    for record in records:
        print(f"\nFrame ID: {record['frame_id']}")
        print(f"Timestamp: {record['timestamp']}")
        print(f"Location: {record['location']}")
        print(f"Altitude: {record['altitude']} metres")
