
import streamlit as st
import pandas as pd
import numpy as np
import time
import json
from pathlib import Path

from database import (
    init_db,
    get_latest_round,
    get_previous_round
)

st.set_page_config(
    page_title="FIREGUARD | Intelligence Report",
    page_icon="🌿",
    layout="wide"
)

from sidebar import show_sidebar

init_db()
show_sidebar()

BASE_DIR = Path(__file__).resolve().parent.parent
AI_REPORT_PATH = BASE_DIR / "fireguard_uploaded_report.json"
AI_PREVIEW_PATH = BASE_DIR / "fireguard_uploaded_prediction.png"


# =====================================================
# DESIGN
# =====================================================

st.markdown("""
<style>
.stApp {
    background: #F7FAF8;
    color: #26372E;
}
.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}
h1, h2, h3, h4 {
    color: #174C35 !important;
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
.report-box {
    background: white;
    border: 1px solid #DFEAE2;
    border-radius: 14px;
    padding: 20px;
    margin-bottom: 12px;
}
.hero {
    background: linear-gradient(120deg, #E7F3EA, #F4F8F4);
    border: 1px solid #D8E8DC;
    border-radius: 16px;
    padding: 25px;
    margin-bottom: 22px;
}
</style>
""", unsafe_allow_html=True)


# =====================================================
# LOAD DATABASE
# =====================================================

latest_round = get_latest_round()
previous_round = get_previous_round()

data = latest_round["data"] if latest_round else None
previous_data = previous_round["data"] if previous_round else None

round_number = latest_round["round_number"] if latest_round else 0

should_replay = st.query_params.get("replay") == "1"

if should_replay:
    del st.query_params["replay"]


# =====================================================
# HEADER
# =====================================================

st.markdown("""
<div class="hero">
    <h1>🌿 FIREGUARD Intelligence Report</h1>
    <h3>Forest Recovery & Risk Assessment</h3>
    <p>
    Understand forest conditions, explore AI decisions,
    and discover which zones need attention first.
    </p>
</div>
""", unsafe_allow_html=True)


# =====================================================
# AI SATELLITE FINDINGS
# =====================================================

st.markdown("## 🛰️ AI Satellite Burn Detection")

if AI_REPORT_PATH.exists():

    try:
        with open(AI_REPORT_PATH, "r", encoding="utf-8") as file:
            ai_report = json.load(file)

        percentages = ai_report.get("class_percentages", {})

        fresh_burn = float(percentages.get("fresh_burn", 0))
        old_burn = float(percentages.get("old_burn", 0))
        clear_area = float(percentages.get("clear", 0))
        cloud = float(percentages.get("cloud", 0))
        shadow = float(percentages.get("shadow", 0))
        water = float(percentages.get("water", 0))

        st.success("AI satellite image analysis loaded successfully.")

        st.caption(
            f"Source: {ai_report.get('input_file', 'Uploaded satellite image')}"
        )

        c1, c2, c3 = st.columns(3)

        c1.metric("🔥 Fresh Burn", f"{fresh_burn:.2f}%")
        c2.metric("Old Burn", f"{old_burn:.2f}%")
        c3.metric("Clear Area", f"{clear_area:.2f}%")

        c4, c5, c6 = st.columns(3)

        c4.metric("Cloud", f"{cloud:.2f}%")
        c5.metric("Shadow", f"{shadow:.2f}%")
        c6.metric("Water", f"{water:.2f}%")

        if AI_PREVIEW_PATH.exists():
            st.image(
                str(AI_PREVIEW_PATH),
                caption="AI Satellite Burn Detection Preview",
                use_container_width=True
            )

        if fresh_burn > 0:
            st.warning(
                f"Fresh burn pixels detected in the uploaded tile: {fresh_burn:.2f}%. "
                "This finding can be considered for further inspection planning."
            )
        else:
            st.info(
                "No fresh burn pixels were detected in the uploaded tile."
            )

        st.caption(
            "Important: These percentages describe the uploaded satellite tile. "
            "They are not assigned to individual robot zones and do not confirm "
            "actual ground conditions. Independent local validation is required."
        )

    except (json.JSONDecodeError, OSError, TypeError, ValueError) as error:
        st.warning(f"AI report could not be loaded: {error}")

else:
    st.info(
        "No satellite AI report available. Open AI Detection and run "
        "an analysis on a Sentinel-2 TIFF image."
    )

st.divider()


# =====================================================
# CHECK MONITORING DATA
# =====================================================

if not data:
    st.warning("No monitoring report is available yet.")
    st.info(
        "Open Mission Control and start an autonomous monitoring mission first."
    )
    st.stop()

st.success(
    f"Monitoring Round {round_number} | "
    f"{len(data)} forest zones inspected successfully"
)


# =====================================================
# ROBOT INSPECTION REPLAY
# =====================================================

if should_replay:

    st.markdown("## 🤖 Autonomous Robot Inspection Replay")

    st.write(
        "Watch how FIREGUARD's virtual robot inspects "
        "each forest zone one by one."
    )

    animation_area = st.empty()
    progress_bar = st.progress(0)

    for current_index in range(len(data)):

        with animation_area.container():

            for row_start in range(0, len(data), 2):

                cols = st.columns(2)

                for offset, col in enumerate(cols):

                    index = row_start + offset

                    if index >= len(data):
                        continue

                    zone = data[index]

                    if index == current_index:
                        background = "#FFF2B3"
                        border = "#E5B800"
                        status = "🤖 Robot is inspecting this zone"
                        text_color = "#765900"

                    elif index < current_index:
                        background = "#E5F3E9"
                        border = "#75B88B"
                        status = "✓ Inspection completed"
                        text_color = "#176B45"

                    else:
                        background = "#F0F3F1"
                        border = "#DCE5DF"
                        status = "Waiting for inspection"
                        text_color = "#64756A"

                    with col:
                        st.markdown(
                            f"""
                            <div style="
                                background:{background};
                                border:2px solid {border};
                                border-radius:12px;
                                padding:18px;
                                margin-bottom:12px;
                                min-height:105px;
                            ">
                                <h4 style="color:#174C35;">
                                    🌲 {zone['zone']}
                                </h4>
                                <p style="
                                    color:{text_color};
                                    font-weight:600;
                                ">
                                    {status}
                                </p>
                            </div>
                            """,
                            unsafe_allow_html=True
                        )

        progress_bar.progress((current_index + 1) / len(data))
        time.sleep(0.6)

    with animation_area.container():

        cols = st.columns(2)

        for index, zone in enumerate(data):

            with cols[index % 2]:

                risk = zone["risk"]

                if risk == "High":
                    background = "#FCE8E8"
                    border = "#E49A9A"
                    status = "🔴 High Risk"

                elif risk == "Medium":
                    background = "#FFF3D6"
                    border = "#E8C46A"
                    status = "🟡 Medium Risk"

                else:
                    background = "#E5F3E9"
                    border = "#75B88B"
                    status = "🟢 Low Risk"

                st.markdown(
                    f"""
                    <div style="
                        background:{background};
                        border:2px solid {border};
                        border-radius:12px;
                        padding:18px;
                        margin-bottom:12px;
                    ">
                        <h4 style="color:#174C35;">
                            🌲 {zone['zone']}
                        </h4>
                        <p style="color:#26372E;font-weight:600;">
                            {status} | Risk Score: {zone['score']}%
                        </p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

    st.success("All forest zones have been inspected successfully!")

st.divider()


# =====================================================
# HELPER FUNCTIONS
# =====================================================

def get_risk_color(risk):
    if risk == "High":
        return "🔴"
    if risk == "Medium":
        return "🟡"
    return "🟢"


def get_risk_explanation(item):

    moisture = item["moisture"]
    temperature = item["temperature"]
    vegetation = item["vegetation"]

    reasons = []

    if moisture < 20:
        reasons.append("Soil moisture is very low, indicating a dry soil condition.")
    elif moisture < 35:
        reasons.append("Soil moisture is moderate and needs continued monitoring.")
    else:
        reasons.append("Soil moisture is relatively favourable in this simulated assessment.")

    if temperature > 45:
        reasons.append("Soil temperature is high and contributes to the risk score.")
    elif temperature > 35:
        reasons.append("Soil temperature is elevated and should be monitored.")
    else:
        reasons.append("Soil temperature is within the lower range of this simulation.")

    if vegetation < 30:
        reasons.append("Vegetation condition is poor, suggesting significant recovery needs.")
    elif vegetation < 60:
        reasons.append("Vegetation condition is moderate and may need recovery support.")
    else:
        reasons.append("Vegetation condition is relatively favourable in this simulation.")

    return reasons


def get_recovery_action(item):

    if item["risk"] == "High":
        return [
            "Give this zone the highest monitoring priority.",
            "Assess soil protection and erosion-control needs.",
            "Monitor soil moisture and vegetation changes closely."
        ]

    elif item["risk"] == "Medium":
        return [
            "Schedule regular follow-up monitoring.",
            "Observe changes in soil moisture.",
            "Support vegetation recovery where required."
        ]

    return [
        "Continue routine monitoring.",
        "Protect existing vegetation.",
        "Check again in the next monitoring round."
    ]


def calculate_factors(item):

    moisture = item["moisture"]
    temperature = item["temperature"]
    vegetation = item["vegetation"]

    dryness = float(np.clip((45 - moisture) / 35, 0, 1))
    heat = float(np.clip((temperature - 25) / 30, 0, 1))
    vegetation_damage = float(np.clip((100 - vegetation) / 100, 0, 1))

    return {
        "Soil Dryness": round(dryness * 100, 1),
        "Temperature Impact": round(heat * 100, 1),
        "Vegetation Damage": round(vegetation_damage * 100, 1)
    }


# =====================================================
# 1. MISSION OVERVIEW
# =====================================================

st.markdown("## 1. Mission Overview")

low_count = sum(1 for x in data if x["risk"] == "Low")
medium_count = sum(1 for x in data if x["risk"] == "Medium")
high_count = sum(1 for x in data if x["risk"] == "High")

average_score = round(
    sum(x["score"] for x in data) / len(data), 1
)

col1, col2, col3, col4 = st.columns(4)

col1.metric("🌲 Zones Inspected", len(data))
col2.metric("🟢 Low Risk", low_count)
col3.metric("🟡 Medium Risk", medium_count)
col4.metric("🔴 High Risk", high_count)

st.markdown("### Overall Simulated Risk Indicator")

st.progress(average_score / 100)
st.write(f"**Average risk score: {average_score}%**")

if average_score < 35:
    st.success("The monitored zones have a relatively low average risk score. Continue routine monitoring.")
elif average_score < 65:
    st.warning("The monitored zones show a moderate average risk score. Some areas may need additional monitoring.")
else:
    st.error("The monitored zones show a high average risk score. Prioritize detailed assessment.")

st.caption(
    "This is a simulated risk indicator, not a scientifically validated "
    "measurement of actual forest health or wildfire probability."
)

st.divider()


# =====================================================
# 2. FOREST CONDITION SUMMARY
# =====================================================

st.markdown("## 2. Forest Condition Summary")

st.write(
    "Environmental readings collected by the virtual robot "
    "during this mission."
)

avg_moisture = round(sum(x["moisture"] for x in data) / len(data), 1)
avg_temperature = round(sum(x["temperature"] for x in data) / len(data), 1)
avg_vegetation = round(sum(x["vegetation"] for x in data) / len(data), 1)

col1, col2, col3 = st.columns(3)

col1.metric("💧 Average Soil Moisture", f"{avg_moisture}%")
col2.metric("🌡️ Average Soil Temperature", f"{avg_temperature}°C")
col3.metric("🌱 Average Vegetation Condition", f"{avg_vegetation}%")

with st.expander("What do these readings mean?"):
    st.markdown("""
    - **Soil Moisture:** Simulated soil moisture reading.
    - **Soil Temperature:** Temperature value generated for each zone.
    - **Vegetation Condition:** Simulated vegetation condition percentage.

    These indicators are used by FIREGUARD's weighted assessment rules.
    """)

st.divider()


# =====================================================
# 3. ZONE EXPLORER
# =====================================================

st.markdown("## 3. Explore Individual Forest Zones")

st.write(
    "Select a forest zone to understand its readings, "
    "risk classification and recovery recommendations."
)

zone_names = [item["zone"] for item in data]

selected_zone = st.selectbox("Choose a forest zone", zone_names)

item = next(x for x in data if x["zone"] == selected_zone)
risk = item["risk"]

st.markdown(f"### {get_risk_color(risk)} {item['zone']}")

if risk == "High":
    st.error("HIGH RISK — This zone needs the highest attention.")
elif risk == "Medium":
    st.warning("MEDIUM RISK — This zone needs continued monitoring.")
else:
    st.success("LOW RISK — Continue routine monitoring in this zone.")

st.markdown("#### 🌍 Environmental Readings")

col1, col2, col3 = st.columns(3)

col1.metric("💧 Soil Moisture", f"{item['moisture']}%")
col2.metric("🌡️ Soil Temperature", f"{item['temperature']}°C")
col3.metric("🌱 Vegetation Condition", f"{item['vegetation']}%")

st.markdown("#### 📊 AI Risk Score")

st.progress(item["score"] / 100)
st.write(f"**{item['score']} / 100**")

st.caption(
    "The score is a weighted assessment indicator, not a wildfire probability."
)

st.markdown("#### 🧠 Why did the system assign this risk?")

for reason in get_risk_explanation(item):
    st.write(f"• {reason}")

st.markdown("#### ⚙️ Risk Assessment Factors")

factors = calculate_factors(item)

for factor, value in factors.items():
    st.write(f"**{factor}: {value}%**")
    st.progress(value / 100)

with st.expander("Understand the assessment rules"):
    st.markdown("""
    | Assessment Factor | Weight |
    |---|---:|
    | Soil Dryness | 35% |
    | Temperature Impact | 30% |
    | Vegetation Damage | 35% |

    - Below 35: Low Risk
    - 35 to below 65: Medium Risk
    - 65 and above: High Risk

    This is a transparent educational demonstration of weighted decision logic.
    """)

st.markdown("#### 🌿 Recommended Recovery Actions")

for index, action in enumerate(get_recovery_action(item), start=1):
    st.write(f"**{index}.** {action}")

st.divider()




# =====================================================
# 4. SMART AI MISSION PRIORITY
# =====================================================

st.markdown("## 4. Smart AI Mission Priority")

st.write(
    "FIREGUARD combines simulated environmental risk assessment "
    "with satellite burn-detection findings to support inspection planning."
)

# Load satellite AI findings
satellite_fresh_burn = 0.0
satellite_old_burn = 0.0
satellite_available = False

if AI_REPORT_PATH.exists():
    try:
        with open(AI_REPORT_PATH, "r", encoding="utf-8") as file:
            priority_report = json.load(file)

        priority_percentages = priority_report.get(
            "class_percentages", {}
        )

        satellite_fresh_burn = float(
            priority_percentages.get("fresh_burn", 0)
        )

        satellite_old_burn = float(
            priority_percentages.get("old_burn", 0)
        )

        satellite_available = True

    except (json.JSONDecodeError, OSError, TypeError, ValueError):
        satellite_available = False


# Satellite findings summary
if satellite_available:

    st.markdown("### 🛰️ Satellite Intelligence")

    col1, col2 = st.columns(2)

    col1.metric(
        "Fresh Burn Detected",
        f"{satellite_fresh_burn:.2f}%"
    )

    col2.metric(
        "Old Burn Detected",
        f"{satellite_old_burn:.2f}%"
    )

    if satellite_fresh_burn > 0:
        st.warning(
            "Satellite analysis detected fresh-burn pixels. "
            "A separate field inspection is recommended to verify conditions."
        )
    else:
        st.success(
            "No fresh-burn pixels detected in the uploaded satellite tile."
        )

else:

    st.info(
        "Satellite AI report is not available. "
        "Mission priority will use environmental risk scores only."
    )


# Rank virtual forest zones using existing risk scores
priority_data = sorted(
    data,
    key=lambda x: x["score"],
    reverse=True
)

st.markdown("### 🤖 Robot Inspection Priority")

for index, zone in enumerate(priority_data, start=1):

    with st.container(border=True):

        col1, col2 = st.columns([3, 1])

        with col1:

            st.markdown(
                f"**Priority {index}: {zone['zone']}**"
            )

            st.caption(
                zone["recommendation"]
            )

            if index == 1:
                st.warning(
                    "Highest simulated environmental risk: "
                    "suggested first follow-up inspection."
                )

        with col2:

            st.metric(
                "Risk Score",
                f"{zone['score']}%"
            )


# Adaptive decision support
st.markdown("### 🧠 Adaptive Decision Recommendation")

if satellite_available and satellite_fresh_burn > 0:

    st.warning(
        f"Satellite AI identified {satellite_fresh_burn:.2f}% fresh-burn "
        "pixels in the uploaded tile. FIREGUARD recommends a separate "
        "verification inspection, alongside the highest-risk virtual zone."
    )

    st.info(
        f"Current virtual robot priority: {priority_data[0]['zone']}. "
        "The satellite tile is not geographically linked to this zone, "
        "so no direct zone-level burn assignment is made."
    )

elif satellite_available:

    st.success(
        "No fresh-burn pixels were detected in the uploaded tile. "
        "Continue prioritizing virtual zones using their environmental risk scores."
    )

else:

    st.info(
        f"Prioritize {priority_data[0]['zone']} based on its highest "
        "simulated environmental risk score."
    )


st.divider()


# =====================================================
# 5. ADAPTIVE RECOVERY VERIFICATION
# =====================================================

st.markdown("## 5. Adaptive Recovery Verification")

st.write(
    "Compare the previous monitoring results with the latest readings."
)

if previous_data:

    comparison_rows = []

    for current in data:

        previous = next(
            (old for old in previous_data if old["zone"] == current["zone"]),
            None
        )

        if previous:

            change = round(current["score"] - previous["score"], 1)

            if change < 0:
                status = "Lower simulated risk"
            elif change > 0:
                status = "Higher simulated risk"
            else:
                status = "No score change"

            comparison_rows.append({
                "Forest Zone": current["zone"],
                "Previous Risk": previous["risk"],
                "Current Risk": current["risk"],
                "Previous Score": previous["score"],
                "Current Score": current["score"],
                "Score Change": change,
                "Assessment": status
            })

    comparison_df = pd.DataFrame(comparison_rows)

    st.dataframe(comparison_df, use_container_width=True, hide_index=True)

    improved = sum(1 for x in comparison_rows if x["Score Change"] < 0)
    worsened = sum(1 for x in comparison_rows if x["Score Change"] > 0)
    unchanged = sum(1 for x in comparison_rows if x["Score Change"] == 0)

    col1, col2, col3 = st.columns(3)

    col1.metric("Lower Risk Score", improved)
    col2.metric("Higher Risk Score", worsened)
    col3.metric("Unchanged Score", unchanged)

    if improved:
        st.success(f"{improved} zone(s) showed a lower simulated risk score.")
    if worsened:
        st.warning(f"{worsened} zone(s) showed a higher simulated risk score.")
    if unchanged:
        st.info(f"{unchanged} zone(s) had no change in their risk score.")

    st.caption(
        "Randomly generated readings do not verify actual ecological recovery."
    )

else:
    st.info(
        "This is the first monitoring round. Run another mission "
        "to activate the before-and-after comparison."
    )

st.divider()


# =====================================================
# 6. FINAL MISSION CONCLUSION
# =====================================================

st.markdown("## 6. FIREGUARD Mission Conclusion")

highest_zone = priority_data[0]
lowest_zone = priority_data[-1]

st.markdown(
    f"""
    <div class="report-box">
        <h3>📝 Automated Mission Summary</h3>
        <p>
        The autonomous robot completed inspection of
        <b>{len(data)} forest zones</b> during monitoring round
        <b>{round_number}</b>.
        </p>
        <p>
        Average simulated risk score: <b>{average_score}%</b>.
        The assessment identified <b>{high_count} high-risk</b>,
        <b>{medium_count} medium-risk</b> and
        <b>{low_count} low-risk</b> zones.
        </p>
        <p>
        <b>{highest_zone['zone']}</b> received the highest risk score
        of <b>{highest_zone['score']}%</b>.
        </p>
        <p>
        <b>{lowest_zone['zone']}</b> received the lowest risk score
        of <b>{lowest_zone['score']}%</b>.
        </p>
        <p>
        FIREGUARD recommends prioritizing higher-risk zones and
        continuing routine monitoring in lower-risk zones.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

st.caption(
    "This conclusion is based on simulated environmental readings "
    "and demonstration-level decision rules."
)


# =====================================================
# 7. COMPLETE DATA
# =====================================================

st.divider()

with st.expander("📁 View Complete Monitoring Dataset"):

    report_df = pd.DataFrame(data)

    st.dataframe(
        report_df,
        use_container_width=True,
        hide_index=True
    )

st.caption(
    "FIREGUARD | AI-Assisted Autonomous Wildfire Recovery Monitoring"
)
