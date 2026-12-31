# FIREGUARD
### AI-Based Forest Fire Detection and Robotic Monitoring System

## 1. Introduction
FIREGUARD is an AI-based software prototype designed to support forest fire detection, monitoring, and risk assessment. It combines artificial intelligence, satellite image analysis, and virtual robotic monitoring.

## 2. Project Objectives
- Detect burned areas using AI and satellite imagery.
- Simulate robotic monitoring of different forest zones.
- Assess environmental fire risk.
- Identify high-priority forest zones.
- Display monitoring information through a dashboard.

## 3. Main Features
- AI-based satellite burned-area detection.
- U-Net with ResNet34 deep learning model.
- Six virtual forest monitoring zones.
- Environmental risk assessment.
- Smart Mission Priority.
- Virtual robot mission simulation and replay.
- Monitoring results and mission history.
- SQLite database integration.

## 4. AI Detection
The system uses a U-Net with ResNet34 model to analyze Sentinel-2 satellite imagery.

The model classifies image pixels into six categories:
- Clear
- Fresh Burn
- Old Burn
- Cloud
- Shadow
- Water

## 5. Virtual Robot Monitoring
The project simulates a virtual robot monitoring six forest zones:
- North Forest
- South Forest
- East Forest
- West Forest
- Central Forest
- River Forest

## 6. Environmental Risk Assessment
The system calculates environmental risk using three factors:

| Factor | Weight |
|---|---:|
| Soil Dryness | 35% |
| Temperature Impact | 30% |
| Vegetation Damage | 35% |

The calculated risk score helps identify priority zones.

## 7. Technologies Used
- Python
- Streamlit
- PyTorch
- U-Net with ResNet34
- Sentinel-2 Satellite Imagery
- NumPy
- Pandas
- SQLite

## 8. Project Structure
- `app.py` – Main Streamlit application
- `database.py` – Database operations
- `sidebar.py` – Dashboard sidebar
- `pages/` – Application pages
- `run_fireguard_inference.py` – AI inference script
- `.streamlit/` – Streamlit configuration

## 9. How to Run the Project

1. Install Python and the required project dependencies.
2. Download or clone the FIREGUARD repository.
3. Open the project folder in VS Code.
4. Set up the required Python environment and dependencies.
5. Run the Streamlit application:

```powershell
python -m streamlit run app.py
```

6. Open the application in your browser:

`http://localhost:8501`

Note: AI inference requires its separate Python environment and model dependencies.

## 10. Current Limitations
- Robot monitoring is simulated; no physical robot is connected.
- AI detection works on uploaded satellite imagery.
- Real-time fire detection is not implemented.
- Validation on local Pakistani forest data is still required.
- Uploaded satellite imagery is not geographically linked to virtual forest zones.

## 11. Future Scope
- Physical autonomous robot integration.
- Real-time satellite data integration.
- Live fire alerts.
- GPS-based forest monitoring.
- Validation using local forest datasets.

## 12. Project Team



**Group Name:** NEXORA

**Group Leader:** Ayesha Asif

**Group Members:**
- Yashffa Maryam
- Eman Riaz
- Mehak Irshad
- Fatima Imran

**Under the Supervision of:**  
Sir Muzammil ul Rehman
---

**Project Name:** FIREGUARD  
**Category:** Artificial Intelligence and Robotics
