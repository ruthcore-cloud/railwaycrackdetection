# Railway Crack Detection System

[![Hardware](https://img.shields.io/badge/Hardware-ESP32-red)](#hardware--prototype)
[![Sensor](https://img.shields.io/badge/Sensor-Piezo_Vibration-blue)](#hardware--prototype)
[![Alerts](https://img.shields.io/badge/Alerts-Real--Time_Dashboard-green)](#dashboard--alerts)
[![License](https://img.shields.io/badge/License-MIT-orange)](LICENSE)

An IoT-based railway track monitoring prototype powered by an **ESP32** and **piezoelectric vibration sensors**. The system detects abnormal track vibrations and potential structural cracks in real time, pushing instant **Green (Normal) / Red (Crack/Anomaly)** alerts to both on-board status LEDs and a live monitoring dashboard.

---

## System Architecture

```mermaid
flowchart LR
    A[<b>Piezoelectric Sensors</b><br/>Track Vibration & Strain] -->|Analog Signal| B[<b>ESP32</b><br/>Signal Processing & Thresholding]
    B -->|Telemetry / Wi-Fi| C[<b>Live ML Dashboard</b><br/>Monitoring & Anomaly Logs]
    B --> D[<b>Hardware LEDs</b><br/>Green: Normal • Red: Alert]
Use code with caution.
```
Hardware & Prototype

• Microcontroller: ESP32 (Wi-Fi enabled)
• Sensors: Piezoelectric vibration/strain sensors
• Indicators: Dual status LEDs (Green = Normal, Red = Crack/Anomaly Alert)

Hardware Alert States


State	Visual Indicator	System Meaning
Normal
	Green LED	Baseline vibration levels — track normal
Crack / Anomaly
	Red LED	Abnormal vibration spike — anomaly detected

(Tip: Add a photo of your assembled ESP32 + sensor prototype and a GPIO pinout table here.)

Dashboard & Alerts

The real-time monitoring dashboard provides live operational visibility:
• Live KPIs: Total sample count and detected anomaly count
• Visual Analytics: Strain trends over time, anomaly detection plots, feature correlations, and anomaly score distributions
• Automated Alerts: Instant visual indicators and alert logs to reduce manual inspection errors
(Tip: Embed a screenshot of your dashboard UI here.)

Quick Start

1. Clone the repository:bash
git clone https://github.com/ruthcore-cloud/railwaycrackdetection.git
cd railwaycrackdetection
Use code with caution.
2. Hardware Setup:
	• Connect the piezoelectric sensor output to the ESP32 analog input pin (along with a parallel load resistor).
	• Connect the Green and Red status LEDs (with current-limiting resistors) to their respective digital GPIO pins.
3. Firmware & Dashboard:
	• Open the firmware file in the Arduino IDE, update your Wi-Fi credentials, and flash it to the ESP32.
	• Install dependencies and launch the dashboard (if running locally):bash
pip install -r requirements.txt
streamlit run app.py
Use code with caution.
4. Monitor: Power on the prototype to view real-time Green/Red LED states and live telemetry on the dashboard.

License

This project is licensed under the MIT License.
