
from datetime import datetime


def is_night_time(timestamp):
    """Check whether the timestamp is during nighttime."""

    try:
        dt = datetime.strptime(
            timestamp,
            "%Y-%m-%d %H:%M:%S"
        )

        return dt.hour >= 20 or dt.hour < 6

    except (ValueError, TypeError):
        return False


def analyze_security_event(description, timestamp):
    """Detect potentially suspicious nighttime activities."""

    description_lower = description.lower()
    alerts = []

    suspicious_keywords = [
        "breaking",
        "climbing",
        "trespassing",
        "sneaking",
        "unauthorized",
        "forced entry",
        "loitering"
    ]

    night = is_night_time(timestamp)

    for keyword in suspicious_keywords:

        if keyword in description_lower:
            alerts.append({
                "alert_type": "Suspicious Activity",
                "severity": "High",
                "message": f"Potential suspicious activity: {keyword}"
            })

    if night and (
        "person" in description_lower or
        "people" in description_lower
    ):
        alerts.append({
            "alert_type": "Nighttime Activity",
            "severity": "Medium",
            "message": "Person detected during nighttime. Review footage."
        })

    return alerts


if __name__ == "__main__":

    test_description = "A person is walking near the main gate."
    test_timestamp = "2026-12-02 00:01:00"

    results = analyze_security_event(
        test_description,
        test_timestamp
    )

    print("SECURITY ALERT RESULTS")

    for alert in results:
        print(alert)
