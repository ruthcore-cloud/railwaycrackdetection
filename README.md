# Railway Crack Detection System

[![Hardware](https://img.shields.io/badge/Hardware-ESP32-red)](#hardware--prototype)
[![Sensor](https://img.shields.io/badge/Sensor-Piezo_Vibration-blue)](#hardware--prototype)
[![Alerts](https://img.shields.io/badge/Alerts-Real--Time_Dashboard-green)](#dashboard--alerts)
[![License](https://img.shields.io/badge/License-MIT-orange)](LICENSE)

An IoT-based railway track monitoring prototype powered by an **ESP32** and **piezoelectric vibration sensors** that detects abnormal track vibrations and potential cracks in real time, pushing instant **Green (Normal) / Red (Crack/Anomaly)** alerts to both hardware LEDs and a live monitoring dashboard.

---

## System Architecture

```mermaid
flowchart LR
    A[<b>Piezoelectric Sensors</b><br/>Track Vibration & Strain] -->|Analog Signal| B[<b>ESP32</b><br/>Signal Processing & Thresholding]
    B -->|Telemetry / Wi-Fi| C[<b>Live ML Dashboard</b><br/>Monitoring & Anomaly Logs]
    B --> D[<b>Hardware LEDs</b><br/>Green: Normal • Red: Alert]
```
Hardware & Prototype
Hardware: ESP32 microcontroller + piezoelectric vibration sensors + status LEDs (Green = Normal, Red = Crack/Anomaly Alert).

Assembled prototype with piezoelectric sensors mounted along the test tracks connected to the ESP32 breadboard setup.

Dashboard & Alerts
Real-time monitoring dashboard displaying sample count, detected anomalies, strain trends, anomaly detection plots, feature correlations, and anomaly score distribution.

Hardware Alert States
State	Visual	Meaning
Normal		Baseline vibration levels — track normal
Crack / Anomaly		Abnormal vibration spike — anomaly detected
Quick Start
Bash
git clone [https://github.com/ruthcore-cloud/railwaycrackdetection.git](https://github.com/ruthcore-cloud/railwaycrackdetection.git)
cd railwaycrackdetection
Connect the piezoelectric sensors and status LEDs to the ESP32.

Flash the firmware onto the ESP32 using the Arduino IDE.

Power on the prototype to monitor Green / Red alerts and view telemetry on the dashboard.

License
This project is licensed under the MIT License.
