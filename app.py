
import streamlit as st
from pathlib import Path

from agent import process_video
from database import initialize_database, get_all_frames

st.set_page_config(
    page_title="Drone Security Analyst",
    page_icon="🚁",
    layout="wide"
)

# Initialize database
initialize_database()

st.title("🚁 Drone Security Analyst")
st.caption("AI-Powered Drone Surveillance and Security Monitoring")

st.divider()

# Sidebar
st.sidebar.title("⚙️ Control Panel")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Video Analysis",
        "Security Alerts",
        "Database Records"
    ]
)

# Dashboard
if page == "Dashboard":

    st.header("Security Dashboard")

    records = get_all_frames()

    total_frames = len(records)

    alert_count = sum(
        1 for record in records
        if record[6] not in (None, "Normal", "Analysis Error")
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Analysed Frames", total_frames)
    col2.metric("Security Events", alert_count)
    col3.metric(
        "Night Monitoring",
        "Enabled",
        help="Nighttime detection uses frame timestamps."
    )

    st.subheader("Recent Drone Activity")

    if records:
        for record in records[-5:]:
            st.write(
                f"Frame {record[0]} | "
                f"{record[1]} | "
                f"{record[2]} | "
                f"{record[6]}"
            )
    else:
        st.info("No drone records available yet.")

# Video Analysis
elif page == "Video Analysis":

    st.header("Upload Drone Video")

    uploaded_video = st.file_uploader(
        "Choose a drone video",
        type=["mp4", "avi", "mov", "mkv"]
    )

    interval = st.slider(
        "Extract one frame every (seconds)",
        min_value=1,
        max_value=30,
        value=5
    )

    if uploaded_video:

        video_path = Path("data") / uploaded_video.name
        video_path.parent.mkdir(parents=True, exist_ok=True)

        video_path.write_bytes(uploaded_video.getvalue())

        st.video(uploaded_video)

        if st.button("Start AI Analysis"):

            with st.spinner(
                "Moondream is analysing your drone footage..."
            ):

                try:
                    results = process_video(
                        str(video_path),
                        interval=interval
                    )

                    st.success("Video analysis completed!")

                    for result in results:

                        st.subheader(
                            f"Frame {result['frame_id']}"
                        )

                        st.image(
                            result["image_path"],
                            width=450
                        )

                        st.write(
                            "**AI Description:**",
                            result["description"]
                        )

                        st.write(
                            "**Event:**",
                            result["event_type"]
                        )

                        for alert in result["alerts"]:
                            st.warning(
                                f"{alert['severity']}: "
                                f"{alert['message']}"
                            )

                except Exception as error:
                    st.error(f"Analysis failed: {error}")

# Security Alerts
elif page == "Security Alerts":

    st.header("🚨 Security Alerts")

    records = get_all_frames()

    alerts_found = [
        record for record in records
        if record[6] not in (
            None,
            "Normal",
            "Analysis Error"
        )
    ]

    if alerts_found:

        for record in alerts_found:

            st.warning(
                f"Frame ID: {record[0]} | "
                f"Time: {record[1]} | "
                f"Location: {record[2]} | "
                f"Event: {record[6]}"
            )

            st.write(record[5])

    else:
        st.success("No security events recorded.")

# Database Records
elif page == "Database Records":

    st.header("🗄️ Stored Drone Records")

    records = get_all_frames()

    if records:

        for record in records:

            with st.expander(
                f"Frame {record[0]} - {record[2]}"
            ):

                st.write("Timestamp:", record[1])
                st.write("Location:", record[2])
                st.write("Altitude:", record[3])
                st.write("Image:", record[4])
                st.write("Description:", record[5])
                st.write("Event:", record[6])

    else:
        st.info("Database is currently empty.")
