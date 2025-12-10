"""
REAL-TIME RAILWAY CRACK DETECTION SYSTEM
Twilio WhatsApp Alerts Enabled
"""

import pandas as pd
import numpy as np
import time
import logging
import joblib
from pathlib import Path
from twilio.rest import Client
from datetime import datetime

# ==========================
# CONFIGURATION
# ==========================
DATA_PATH = Path('data/sensor_readings.csv')
MODEL_PATH = Path('models/crack_detector.pkl')
SCALER_PATH = Path('models/scaler.pkl')
TWILIO_NUMBER = 'whatsapp::+14155238886'  # Your Twilio WhatsApp number
ALERT_COOLDOWN = 300  # seconds
SAMPLING_INTERVAL = 0.5  # seconds

# Twilio credentials
TWILIO_SID = 'ACc8188678daec5386969cc4db5dc97678'
TWILIO_AUTH = '5ac667f071d6891c4ddbc94cd169a7b2'
TO_NUMBER = 'whatsapp:+917305407028'  # Your number to receive alerts
client = Client(TWILIO_SID, TWILIO_AUTH)

# ==========================
# LOGGING SETUP
# ==========================
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[logging.StreamHandler()]
)

# ==========================
# LOAD MODEL AND SCALER
# ==========================
try:
    model = joblib.load(MODEL_PATH)
    scaler = joblib.load(SCALER_PATH)
    logging.info("Model and scaler loaded successfully.")
except FileNotFoundError as e:
    logging.error(f"Required file not found: {e}")
    exit(1)

# ==========================
# READ DATA
# ==========================
try:
    df = pd.read_csv(DATA_PATH)
    logging.info(f"Loaded {len(df)} rows from {DATA_PATH}")
except FileNotFoundError:
    logging.error(f"Data file not found: {DATA_PATH}")
    exit(1)

# Only use features that match scaler training
FEATURES = ['avg_strain', 'max_deviation', 'total_vibrations']

if not all(f in df.columns for f in FEATURES):
    logging.error(f"Data is missing required features: {FEATURES}")
    exit(1)

# ==========================
# ALERT FUNCTION
# ==========================
last_alert_time = 0
def send_alert(message):
    global last_alert_time
    current_time = time.time()
    if current_time - last_alert_time >= ALERT_COOLDOWN:
        try:
            client.messages.create(
                body=message,
                from_=TWILIO_NUMBER,
                to=TO_NUMBER
            )
            logging.info(f"Alert sent: {message}")
            last_alert_time = current_time
        except Exception as e:
            logging.error(f"Failed to send alert: {e}")

# ==========================
# REAL-TIME MONITORING LOOP
# ==========================
logging.info("Starting monitoring... Press Ctrl+C to stop")
try:
    idx = 0
    while True:
        row = df.iloc[idx]
        X = row[FEATURES].values.reshape(1, -1)
        X_scaled = scaler.transform(X)
        try:
            pred = model.predict(X_scaled)[0]
        except Exception as e:
            logging.error(f"Error in anomaly detection: {e}")
            pred = 1  # default to normal

        avg_strain = row['avg_strain']
        if pred == -1:
            logging.warning(f"Anomaly detected! avg_strain={avg_strain:.4f}")
            send_alert(f"🚨 Railway Crack Detected! Avg Strain: {avg_strain:.4f}")

            logging.info(f"Normal reading: avg_strain={avg_strain:.4f}")

        # Next row
        idx += 1
        if idx >= len(df):
            logging.info("Reached end of CSV, looping back to start")
            idx = 0
        time.sleep(SAMPLING_INTERVAL)

except KeyboardInterrupt:
    logging.info("System stopped by user")

logging.info("System shutdown")
