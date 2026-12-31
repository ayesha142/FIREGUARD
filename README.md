
![FIREGUARD Project Banner](screenshots/fireguard-banner.png)
# FIREGUARD

### AI-Based Forest Fire Detection and Robotic Monitoring System

**An AI and Robotics Project**

---

## 1. Project Overview

FIREGUARD is an AI-based software prototype designed to support forest fire detection, environmental monitoring, and fire-risk assessment.

The system combines deep learning-based satellite image analysis with a virtual robotic monitoring simulation. It analyzes Sentinel-2 satellite imagery to identify burned areas and provides environmental risk assessments for different simulated forest zones.

The project demonstrates how Artificial Intelligence and Robotics concepts can contribute to forest monitoring and early fire-risk awareness.

**FIREGUARD Dashboard:**

![FIREGUARD Dashboard](screenshots/Screenshot_31-12-2026_11263_localhost.jpeg)

## 2. Project Objectives

- Detect burned areas using AI and satellite imagery.
- Classify satellite image pixels into different land and environmental categories.
- Simulate robotic monitoring across multiple forest zones.
- Assess environmental conditions and potential fire risk.
- Identify high-priority forest zones.
- Maintain mission history and monitoring reports.
- Provide an interactive dashboard for monitoring and analysis.

## 3. Project Team

**Group Name:** NEXORA

**Group Leader:** Ayesha Asif

**Group Members:**
- Yashffa Maryam
- Eman Riaz
- Mehak Irshad
- Fatima Imran

**Subject:** Robotics

**University:** The Islamia University of Bahawalpur

**Under the Supervision of:**  
Sir Muzammil ul Rehman

## 4. System Overview

FIREGUARD consists of two main components:

### 4.1 AI-Based Satellite Image Detection

The AI component analyzes compatible Sentinel-2 satellite imagery using a deep learning segmentation model.

It identifies different pixel categories, including burned areas, water, clouds, shadows, and clear land.

### 4.2 Virtual Robotic Forest Monitoring

The robotics component simulates a robot monitoring six virtual forest zones.

The simulation uses environmental readings to calculate risk scores and identify monitoring priorities.

The robot operates in a software simulation; no physical robot hardware is connected.

## 5. Main Features and Implementation

### 5.1 AI-Based Burned Area Detection

- Deep learning-based satellite image segmentation.
- U-Net architecture with ResNet34 backbone.
- Analysis of compatible 13-band Sentinel-2 imagery.
- Pixel-level classification of satellite images.
- Prediction visualization and class percentage reports.

**AI Detection Interface:**

![FIREGUARD AI Detection](screenshots/Screenshot_31-12-2026_1214_localhost.jpeg)

### 5.2 Satellite Image Classification

The model identifies six classes:

| Class | Description |
|---|---|
| Clear | Clear land areas |
| Fresh Burn | Recently burned areas |
| Old Burn | Previously burned areas |
| Cloud | Cloud-covered areas |
| Shadow | Shadow regions |
| Water | Water bodies |

### 5.3 Virtual Robot Monitoring

The system simulates monitoring across six forest zones:

1. North Forest
2. South Forest
3. East Forest
4. West Forest
5. Central Forest
6. River Forest

### 5.4 Environmental Risk Assessment

The system calculates environmental risk using three factors:

| Environmental Factor | Weight |
|---|---:|
| Soil Dryness | 35% |
| Temperature Impact | 30% |
| Vegetation Damage | 35% |

The weighted score helps determine the risk level of each simulated zone.

### 5.5 Smart Mission Priority

The system identifies high-priority zones using the simulated environmental risk assessment.

It also provides satellite-based findings as a separate verification advisory.

### 5.6 Monitoring Dashboard

The dashboard provides:

- Mission overview
- Environmental summaries
- Forest zone exploration
- Risk assessment
- Monitoring results
- Mission history
- Adaptive recommendations
- Virtual robot mission replay

### 5.7 Database Integration

SQLite is used to store monitoring rounds and their associated readings for historical review.

## 6. Monitoring Results and Mission Reports

FIREGUARD provides a monitoring results interface for reviewing mission data, environmental conditions, risk assessment, and monitoring history.

**Monitoring Results Interface:**

![FIREGUARD Monitoring Results](screenshots/Screenshot_31-12-2026_12330_localhost.jpeg)

## 7. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | Interactive dashboard |
| PyTorch | Deep learning framework |
| U-Net | Image segmentation architecture |
| ResNet34 | Model backbone |
| NumPy | Numerical operations |
| Pandas | Data handling |
| SQLite | Mission history storage |
| Sentinel-2 | Satellite imagery source |
| tifffile | TIFF image processing |

## 8. AI Model and Dataset

**Model:** `neet1797/burn2scar-unet-r34`

**Dataset:** `neet1797/burn2scar`

The model uses U-Net with a ResNet34 backbone for satellite image segmentation.

It requires compatible 13-band Sentinel-2 Level-1C imagery in the expected band order.

**Model Repository:**  
https://huggingface.co/neet1797/burn2scar-unet-r34

**Dataset Repository:**  
https://huggingface.co/datasets/neet1797/burn2scar

## 9. Project Structure

The main project files include:

- `app.py` – Main Streamlit dashboard.
- `database.py` – SQLite database operations.
- `sidebar.py` – Dashboard sidebar.
- `pages/2_Monitoring_Results.py` – Monitoring reports and results.
- `pages/3_AI_Detection.py` – AI satellite image detection interface.
- `run_fireguard_inference.py` – AI inference script.
- `.streamlit/config.toml` – Streamlit configuration.
- `fireguard_test_comparison.png` – Test comparison visualization.
- `fireguard_uploaded_prediction.png` – Saved prediction visualization.
- `screenshots/` – Project interface screenshots.

## 10. Installation and Execution

### System Requirements

- Windows 10 or Windows 11.
- Python environment compatible with the project dependencies.
- VS Code or another Python development environment.
- Internet connection for initial dependency and model setup.
- Compatible Sentinel-2 TIFF imagery for AI detection.

### Step 1: Download the Project

Clone the repository:

```bash
git clone https://github.com/ayesha142/FIREGUARD.git
```

### Step 2: Open the Project

Open the FIREGUARD folder in VS Code.

### Step 3: Set Up Dependencies

Create and configure the required Python environments and install the dependencies for the dashboard and AI inference components.

The AI inference component uses a separate Python environment from the main Streamlit application.

### Step 4: Run the Application

Open the VS Code terminal in the project directory and execute:

```powershell
.\venv\Scripts\python.exe -m streamlit run app.py
```

### Step 5: Open the Dashboard

Open the following address in your browser:

```text
http://localhost:8501
```

The FIREGUARD dashboard will be displayed.

### AI Detection Requirements

AI inference requires a compatible 13-band Sentinel-2 TIFF image and the required model dependencies.

A normal single-band image is not a substitute for the expected 13-band input.

## 11. Testing and Validation

The project has been tested using sample and unseen satellite imagery.

A test on one unseen tile produced the following reported results:

| Evaluation Metric | Result |
|---|---:|
| Precision | 91.89% |
| Recall | 49.20% |
| F1 Score | 64.09% |
| IoU | 47.15% |

These metrics represent one unseen test tile and should not be interpreted as full-dataset accuracy or validation on Pakistani forest data.

The Streamlit dashboard, monitoring reports, mission history, and virtual robot simulation have also been tested.

## 12. Current Limitations

- Robot monitoring is software-based simulation, not a physical robot.
- Real-time satellite data integration is not implemented.
- Real-time fire alerts are not implemented.
- AI detection requires compatible 13-band satellite imagery.
- Validation using local Pakistani forest datasets is still required.
- Uploaded satellite imagery is not geographically linked to the six virtual monitoring zones.
- The system provides monitoring and risk-assessment support, not confirmed real-world fire alerts.

## 13. Future Development

Possible future improvements include:

- Integration with a physical autonomous robot.
- GPS-based forest monitoring.
- Real-time satellite data integration.
- Live fire alert notifications.
- Validation using local forest datasets.
- Improved environmental sensor integration.
- More advanced autonomous monitoring and navigation.
- Geographic integration of satellite findings with monitoring zones.

## 14. References and Credits

**AI Model:**  
https://huggingface.co/neet1797/burn2scar-unet-r34

**Dataset:**  
https://huggingface.co/datasets/neet1797/burn2scar

**Deep Learning Architecture:** U-Net with ResNet34 backbone.

**Satellite Data Source:** Sentinel-2.

The model and dataset are credited to their respective creators. FIREGUARD integrates these resources into a custom software-based forest monitoring and virtual robotics demonstration.

---

## 15. Project Repository

**Project Name:** FIREGUARD

**Group:** NEXORA

**Category:** Artificial Intelligence and Robotics

**GitHub Repository:**  
https://github.com/ayesha142/FIREGUARD
