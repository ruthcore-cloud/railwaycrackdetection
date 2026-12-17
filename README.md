# Railway Crack Detection System

[![Hardware](https://img.shields.io/badge/Hardware-ESP32-red)](https://github.com/ruthcore-cloud/railwaycrackdetection/blob/master/assets/esp32.jpg)
[![Prototype](https://img.shields.io/badge/Prototype-Track_Testbed-purple)](https://github.com/ruthcore-cloud/railwaycrackdetection/blob/master/assets/prototype.jpg)
[![Sensor](https://img.shields.io/badge/Sensor-Piezo_Vibration-blue)](https://github.com/ruthcore-cloud/railwaycrackdetection/blob/master/assets/peizo%20sensor.jpg)
[![Alerts](https://img.shields.io/badge/Alerts-Real--Time_Dashboard-green)](https://github.com/ruthcore-cloud/railwaycrackdetection/blob/master/assets/dashboardd.jpg)
[![License](https://img.shields.io/badge/License-MIT-orange)](LICENSE)

An IoT-based railway track monitoring prototype powered by an **ESP32** and **piezoelectric vibration sensors**. It detects abnormal track vibrations and potential structural cracks in real time, triggering **Green (Normal)** or **Red (Crack/Anomaly)** alerts on both hardware LEDs and a live monitoring dashboard.

---

## System Architecture

```mermaid
flowchart LR
    A["Piezoelectric Sensors<br/>Track Vibration & Strain"] -->|Analog Signal| B["ESP32<br/>Signal Processing & Thresholding"]
    B -->|Telemetry / Wi-Fi| C["Live ML Dashboard<br/>Monitoring & Anomaly Logs"]
    B --> D["Hardware LEDs<br/>Green: Normal • Red: Alert"]
```
## Hardware & Prototype

Built around an **ESP32** and **piezoelectric vibration/strain sensors** mounted directly along a rail testbed to pick up mechanical stress changes as they happen:

- **Controller:** ESP32 with built-in Wi-Fi for live telemetry
- **Sensing Layer:** Piezoelectric vibration & strain sensors along the track assembly
- **On-Board Indicators:** Dual status LEDs (**Green** = Normal, **Red** = Crack/Anomaly Alert)

![Railway Crack Detection Prototype](assets/prototype.jpg)

*Full testbed assembly with piezoelectric sensors mounted along the tracks and wired to the ESP32 setup.*

---
## Project Structure

```text
railwaycrackdetection/
├── assets/                          # Prototype, dashboard, and LED alert visuals
├── data/                            # Raw / input sensor datasets
├── logs/                            # Runtime & detection logs
├── models/                          # Saved trained ML models
├── .gitignore                       # Ignored files & build artifacts
├── README.md                        # Project overview and setup guide
├── dashboard.py                     # Interactive monitoring dashboard
├── railways_sheet.csv               # Railway dataset sheet
├── realtime_crack_detector.py       # Real-time vibration/anomaly detection script
├── requirements.txt                 # Python dependencies
├── train_model.py                   # Model training pipeline
└── vibration_analysis_results.csv   # Generated analysis & anomaly outputs
```

## Dashboard & Alerts

Instead of waiting for manual track patrols, the dashboard surfaces live strain behavior and anomaly signals at a glance—tracking total samples, flagged anomalies, strain over time, anomaly detection plots, feature correlations, and anomaly score distributions.

![Vibration & Strain ML Analysis Dashboard](assets/dashboardd.jpg)

*Live monitoring view highlighting strain trends, anomaly flags, feature correlations, and score distributions.*

### Hardware Alert States

| State | Visual | What It Means |
| :--- | :---: | :--- |
| **Normal** | ![Green Alert](assets/alert%20green.jpg) | Baseline vibration levels — track operating normally |
| **Crack / Anomaly** | ![Red Alert](assets/alert%20red.jpg) | Sharp vibration/strain spike — potential crack or anomaly flagged |

---

## Quick Start

```bash
git clone https://github.com/ruthcore-cloud/railwaycrackdetection.git
cd railwaycrackdetection
pip install -r requirements.txt
python train_model.py
python realtime_crack_detector.py
streamlit run dashboard.py
```
## License
This project is licensed under the MIT License.

