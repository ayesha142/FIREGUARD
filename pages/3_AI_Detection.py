
import streamlit as st
import json
import subprocess
import tempfile
from pathlib import Path

st.set_page_config(
    page_title="FIREGUARD | AI Detection",
    page_icon="🛰️",
    layout="wide"
)

from sidebar import show_sidebar
show_sidebar()

BASE_DIR = Path(__file__).resolve().parent.parent
AI_PYTHON = BASE_DIR / "ai_venv" / "Scripts" / "python.exe"
INFERENCE_SCRIPT = BASE_DIR / "run_fireguard_inference.py"

REPORT_PATH = BASE_DIR / "fireguard_uploaded_report.json"
PREVIEW_PATH = BASE_DIR / "fireguard_uploaded_prediction.png"
VALIDATION_PATH = BASE_DIR / "fireguard_test_comparison.png"

st.markdown("""
<style>
.stApp {
    background: #F7FAF8;
    color: #24352D;
}
h1, h2, h3 {
    color: #174C35 !important;
}
[data-testid="stMetric"] {
    background: white;
    border: 1px solid #E1EBE4;
    border-radius: 12px;
    padding: 15px;
}
</style>
""", unsafe_allow_html=True)

st.title("🛰️ AI Burned Area Detection")

st.write(
    "FIREGUARD uses a trained U-Net ResNet34 model "
    "to analyse compatible Sentinel-2 satellite imagery."
)

st.info(
    "Required input: 13-band Sentinel-2 Level-1C GeoTIFF. "
    "Single-band TIFF, JPG and PNG are not valid model inputs."
)

st.divider()

# -------------------------------------------------
# UPLOAD AND INFERENCE
# -------------------------------------------------

st.subheader("Upload Satellite Image")

uploaded_file = st.file_uploader(
    "Choose a 13-band Sentinel-2 TIFF",
    type=["tif", "tiff"]
)

if uploaded_file is not None:

    st.success(f"Selected file: {uploaded_file.name}")

    if st.button(
        "🚀 Run AI Detection",
        type="primary",
        use_container_width=True
    ):

        if not AI_PYTHON.exists():
            st.error("AI Python environment not found.")

        elif not INFERENCE_SCRIPT.exists():
            st.error("Inference script not found.")

        else:

            temp_path = None

            try:
                with tempfile.NamedTemporaryFile(
                    suffix=".tif",
                    delete=False
                ) as temp_file:

                    temp_file.write(uploaded_file.getvalue())
                    temp_path = Path(temp_file.name)

                with st.spinner("Analysing satellite image..."):

                    result = subprocess.run(
                        [
                            str(AI_PYTHON),
                            str(INFERENCE_SCRIPT),
                            str(temp_path)
                        ],
                        cwd=str(BASE_DIR),
                        capture_output=True,
                        text=True,
                        timeout=300
                    )

                if result.returncode == 0 and REPORT_PATH.exists():

                    report = json.loads(
                        REPORT_PATH.read_text(encoding="utf-8")
                    )

                    st.session_state["fireguard_report"] = report
                    st.success("AI prediction completed successfully!")

                else:

                    error_text = result.stderr or result.stdout or ""

                    if "Expected a 3D TIFF" in error_text:
                        st.error(
                            "Invalid TIFF: this image is single-band. "
                            "Please upload a compatible 13-band Sentinel-2 image."
                        )
                    else:
                        st.error("AI prediction failed.")
                        st.code(error_text[-3000:])

            except subprocess.TimeoutExpired:
                st.error("Prediction timed out. Try a suitable smaller image.")

            except Exception as error:
                st.error(f"Error: {error}")

            finally:
                if temp_path and temp_path.exists():
                    temp_path.unlink()

# -------------------------------------------------
# LOAD EXISTING SUCCESSFUL PREDICTION
# -------------------------------------------------

if "fireguard_report" not in st.session_state and REPORT_PATH.exists():

    try:
        st.session_state["fireguard_report"] = json.loads(
            REPORT_PATH.read_text(encoding="utf-8")
        )
    except (json.JSONDecodeError, OSError):
        pass

# -------------------------------------------------
# DISPLAY ACTUAL AI RESULTS
# -------------------------------------------------

report = st.session_state.get("fireguard_report")

if report:

    st.divider()
    st.subheader("Actual AI Prediction Results")

    percentages = report.get("class_percentages", {})

    col1, col2 = st.columns(2)

    col1.metric(
        "Valid Pixels",
        f"{report.get('valid_pixels', 0):,}"
    )

    col2.metric(
        "Fresh Burn Detected",
        f"{percentages.get('fresh_burn', 0):.2f}%"
    )

    if PREVIEW_PATH.exists():
        st.image(
            str(PREVIEW_PATH),
            caption="Satellite AI Prediction Overlay",
            use_container_width=True
        )

    st.subheader("Detected Land Classes")

    for class_name, percentage in percentages.items():

        st.write(
            f"**{class_name.replace('_', ' ').title()}:** "
            f"{float(percentage):.2f}%"
        )

        st.progress(
            min(max(float(percentage) / 100, 0), 1)
        )

    st.subheader("Prediction Information")

    st.write(
        f"**Input image:** {report.get('input_file', 'Previously analysed image')}"
    )

    st.write(
        f"**Image dimensions:** {report.get('image_shape', 'Not available')}"
    )

    st.write("**AI Architecture:** U-Net with ResNet34")
    st.write("**Input bands:** 13 Sentinel-2 spectral bands")
    st.write("**Processing:** Local CPU inference")

    st.caption(
        "This prediction is not a confirmed fire report. "
        "Independent ground verification is required."
    )

else:

    st.warning(
        "No previous AI prediction report is available. "
        "Upload a compatible Sentinel-2 image to generate results."
    )

# -------------------------------------------------
# VALIDATION SAMPLE
# -------------------------------------------------

st.divider()
st.subheader("Previously Tested AI Model")

st.write(
    "This comparison belongs to an earlier unseen test tile."
)

if VALIDATION_PATH.exists():

    st.image(
        str(VALIDATION_PATH),
        caption="Original Satellite | Ground Truth | AI Prediction",
        use_container_width=True
    )

col1, col2, col3, col4 = st.columns(4)

col1.metric("Precision", "91.89%")
col2.metric("Recall", "49.20%")
col3.metric("F1 Score", "64.09%")
col4.metric("IoU", "47.15%")

st.caption(
    "These metrics represent one unseen test tile only, "
    "not full-dataset accuracy."
)

st.caption(
    "FIREGUARD | AI-Powered Wildfire Detection and Recovery Intelligence"
)
