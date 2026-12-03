
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "data" / "drone_security.db"


def connect_db():
    """Connect to the SQLite database."""
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(DB_PATH)


def initialize_database():
    """Create the frames table if it does not exist."""

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS frames (
            frame_id INTEGER PRIMARY KEY,
            timestamp TEXT,
            location TEXT,
            altitude REAL,
            image_path TEXT,
            description TEXT,
            event_type TEXT
        )
    """)

    connection.commit()
    connection.close()


def save_telemetry(record):
    """Save drone telemetry into the database."""

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO frames
        (frame_id, timestamp, location, altitude)
        VALUES (?, ?, ?, ?)
        ON CONFLICT(frame_id) DO UPDATE SET
            timestamp = excluded.timestamp,
            location = excluded.location,
            altitude = excluded.altitude
    """, (
        record["frame_id"],
        record["timestamp"],
        record["location"],
        record["altitude"]
    ))

    connection.commit()
    connection.close()


def save_observation(frame_id, image_path, description, event_type):
    """Save AI image analysis for an existing frame."""

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE frames
        SET image_path = ?,
            description = ?,
            event_type = ?
        WHERE frame_id = ?
    """, (image_path, description, event_type, frame_id))

    connection.commit()
    connection.close()


def get_all_frames():
    """Retrieve all stored drone frames."""

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM frames ORDER BY timestamp")

    records = cursor.fetchall()
    connection.close()

    return records


def save_alert(frame_id, timestamp, location, alert_type, severity, message):
    """Store a security alert in SQLite."""

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS alerts (
            alert_id INTEGER PRIMARY KEY AUTOINCREMENT,
            frame_id INTEGER,
            timestamp TEXT,
            location TEXT,
            alert_type TEXT,
            severity TEXT,
            message TEXT
        )
    """)

    cursor.execute("""
        INSERT INTO alerts
        (frame_id, timestamp, location, alert_type, severity, message)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        frame_id,
        timestamp,
        location,
        alert_type,
        severity,
        message
    ))

    connection.commit()
    connection.close()


def get_all_alerts():
    """Retrieve all security alerts."""

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM alerts
        ORDER BY timestamp DESC
    """)

    records = cursor.fetchall()
    connection.close()

    return records


if __name__ == "__main__":

    from telemetry import generate_telemetry

    initialize_database()

    records = generate_telemetry()

    for record in records:
        save_telemetry(record)

    print("Database created successfully!")
    print("\nStored drone records:")

    for frame in get_all_frames():
        print(frame)
