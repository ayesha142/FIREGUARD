
import streamlit as st
import numpy as np
import time
import json
from pathlib import Path

from database import (
    init_db,
    save_round,
    get_latest_round,
    get_previous_round
)

st.set_page_config(
    page_title="FIREGUARD | Mission Control",
    page_icon="🌿",
    layout="wide"
)

from sidebar import show_sidebar

init_db()
show_sidebar()


# ---------- DESIGN ----------
st.markdown("""
<style>
.stApp {
    background: #F7FAF8;
    color: #24352D;
}
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1250px;
}
h1, h2, h3 {
    color: #174C35 !important;
}
p, label {
    color: #52645A;
}
div.stButton > button,
div.stButton > button:hover,
div.stButton > button:focus,
div.stButton > button:active {
    background-color: #176B45 !important;
    color: #FFFFFF !important;
    border: none !important;
    opacity: 1 !important;
    font-weight: 700 !important;
    border-radius: 9px;
    transition: background-color 0.2s ease;
}
div.stButton > button:hover {
    background-color: #105536 !important;
}
div.stButton > button p,
div.stButton > button:hover p {
    color: #FFFFFF !important;
    opacity: 1 !important;
}
[data-testid="stSidebar"] {
    background: #EFF6F1;
}
[data-testid="stMetric"] {
    background: white;
    border: 1px solid #E1EBE4;
    border-radius: 12px;
    padding: 15px;
}
.zone-card {
    background: white;
    border: 1px solid #E0EAE3;
    border-radius: 12px;
    padding: 18px;
    margin-bottom: 12px;
    min-height: 105px;
}
.zone-low {
    border-left: 5px solid #23965B;
}
.zone-medium {
    border-left: 5px solid #E5A323;
}
.zone-high {
    border-left: 5px solid #D94B4B;
}
.hero {
    background: #EAF4ED;
    border: 1px solid #D8E9DC;
    padding: 24px;
    border-radius: 16px;
    margin-bottom: 22px;
}
</style>
""", unsafe_allow_html=True)


ZONES = [
    "North Forest",
    "South Forest",
    "East Forest",
    "West Forest",
    "Central Forest",
    "River Forest"
]


# ---------- RISK ASSESSMENT ----------
def assess_risk(moisture, temperature, vegetation):

    dryness = np.clip((45 - moisture) / 35, 0, 1)
    heat = np.clip((temperature - 25) / 30, 0, 1)
    vegetation_damage = np.clip((100 - vegetation) / 100, 0, 1)

    score = (
        dryness * 0.35
        + heat * 0.30
        + vegetation_damage * 0.35
    )

    if score < 0.35:
        risk = "Low"
        recommendation = (
            "Continue routine monitoring and protect existing vegetation."
        )

    elif score < 0.65:
        risk = "Medium"
        recommendation = (
            "Monitor soil moisture and support vegetation recovery."
        )

    else:
        risk = "High"
        recommendation = (
            "Prioritize this zone for soil protection and recovery assessment."
        )

    return risk, round(float(score * 100), 1), recommendation


def generate_readings():

    moisture = round(float(np.random.uniform(8, 65)), 1)
    temperature = round(float(np.random.uniform(22, 55)), 1)
    vegetation = round(float(np.random.uniform(10, 95)), 1)

    risk, score, recommendation = assess_risk(
        moisture, temperature, vegetation
    )

    return {
        "moisture": moisture,
        "temperature": temperature,
        "vegetation": vegetation,
        "risk": risk,
        "score": score,
        "recommendation": recommendation
    }


# ---------- FOREST MAP ----------
def show_forest_map(completed_data=None):

    st.markdown("### 🌲 Forest Monitoring Map")
    st.caption(
        "Six virtual forest zones monitored by the autonomous robot."
    )

    for row in range(3):

        cols = st.columns(2)

        for col_index in range(2):

            zone_index = row * 2 + col_index
            zone_name = ZONES[zone_index]

            with cols[col_index]:

                if completed_data and zone_index < len(completed_data):

                    risk = completed_data[zone_index]["risk"]

                    if risk == "High":
                        css_class = "zone-high"
                        status = "🔥 High Risk"

                    elif risk == "Medium":
                        css_class = "zone-medium"
                        status = "⚠️ Medium Risk"

                    else:
                        css_class = "zone-low"
                        status = "🌿 Low Risk"

                    st.markdown(
                        f"""
                        <div class="zone-card {css_class}">
                            <h4>🌳 {zone_name}</h4>
                            <b>{status}</b>
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                else:

                    st.markdown(
                        f"""
                        <div class="zone-card">
                            <h4>🌳 {zone_name}</h4>
                            <span style="color:#829187">
                            Waiting for inspection
                            </span>
                        </div>
                        """,
                        unsafe_allow_html=True
                    )


# ---------- ROBOT MISSION ----------
def run_mission():

    readings = []

    progress = st.progress(0)
    status = st.empty()

    for index, zone in enumerate(ZONES):

        status.info(
            f"🤖 Autonomous robot is inspecting: {zone}"
        )

        time.sleep(0.8)

        zone_reading = generate_readings()
        zone_reading["zone"] = zone
        readings.append(zone_reading)

        progress.progress((index + 1) / len(ZONES))

    status.success("Mission completed successfully!")

    return readings


# ---------- LOAD DATABASE ----------
latest_round = get_latest_round()
previous_round = get_previous_round()

current_data = latest_round["data"] if latest_round else None
round_number = latest_round["round_number"] if latest_round else 0


# ---------- HEADER ----------
st.markdown(
    """
    <div class="hero">
        <h1>🌿 FIREGUARD</h1>
        <h3>Forest Intelligence & Monitoring Dashboard</h3>
        <p>
        AI-powered autonomous wildfire recovery monitoring
        and adaptive decision support system.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)


# ---------- DASHBOARD METRICS ----------
col1, col2, col3 = st.columns(3)

col1.metric("Monitoring Zones", "06")
col2.metric("Monitoring Rounds", round_number)
col3.metric(
    "System Status",
    "Ready" if current_data is None else "Data Available"
)
# ---------- AI SATELLITE BURN DETECTION ----------
st.markdown("## 🛰️ AI Satellite Burn Detection")

report_path = Path(__file__).parent / "fireguard_uploaded_report.json"
preview_path = Path(__file__).parent / "fireguard_uploaded_prediction.png"

if report_path.exists():

    try:
        with open(report_path, "r", encoding="utf-8") as file:
            ai_report = json.load(file)

        percentages = ai_report.get("class_percentages", {})

        st.success("AI satellite image analysis is available.")

        st.caption(
            f"Source image: {ai_report.get('input_file', 'Uploaded satellite image')}"
        )

        a, b, c = st.columns(3)

        a.metric(
            "Fresh Burn",
            f"{percentages.get('fresh_burn', 0):.2f}%"
        )

        b.metric(
            "Old Burn",
            f"{percentages.get('old_burn', 0):.2f}%"
        )

        c.metric(
            "Clear Area",
            f"{percentages.get('clear', 0):.2f}%"
        )

        if preview_path.exists():
            st.image(
                str(preview_path),
                caption="AI Burn Detection Preview",
                use_container_width=True
            )

        st.caption(
            "Note: These percentages describe the uploaded satellite tile. "
            "They do not identify a specific robot zone or confirm field conditions."
        )

    except (json.JSONDecodeError, OSError, TypeError, ValueError) as error:
        st.warning(f"Could not read the AI report: {error}")

else:
    st.info(
        "No AI satellite analysis available yet. "
        "Open AI Detection and upload a Sentinel-2 TIFF image."
    )
st.divider()

st.markdown("## Mission Control")

st.write(
    "Launch an autonomous monitoring mission. "
    "The virtual robot will visit all six forest zones, "
    "collect simulated readings and assess their recovery risk."
)

st.info(
    "Simulation mode: environmental readings are generated "
    "for demonstration purposes and are not real sensor measurements."
)

show_forest_map(current_data)

st.divider()

st.markdown("### 🚀 Mission Operations")

if st.button(
    "▶  Start Autonomous Monitoring Mission",
    type="primary",
    use_container_width=True
):

    new_data = run_mission()

    saved_round_number = save_round(new_data)

    st.success("Monitoring saved. Opening your report...")

    # Replay is requested only for this new mission.
    st.query_params["replay"] = "1"

    time.sleep(1)

    st.switch_page("pages/2_Monitoring_Results.py")


if current_data is not None:

    st.success("Your latest monitoring report is ready.")

    if st.button(
        "📊 View Monitoring Results",
        use_container_width=True
    ):
        st.switch_page("pages/2_Monitoring_Results.py")


st.caption(
    "FIREGUARD | Software-Based Autonomous Monitoring Simulation"
)
