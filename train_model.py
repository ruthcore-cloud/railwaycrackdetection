"""
Railway Crack Detection - Model Training Script
Converts your Google Colab code to VS Code with model saving
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.ensemble import RandomForestClassifier, IsolationForest
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
import joblib
from pathlib import Path
import warnings
warnings.filterwarnings('ignore')

# =========================================
# CREATE DIRECTORIES
# =========================================
Path('models').mkdir(exist_ok=True)
Path('logs').mkdir(exist_ok=True)
Path('plots').mkdir(exist_ok=True)

# =========================================
# CONFIGURATION
# =========================================
CONFIG = {
    'csv_path': 'railways_sheet.csv',  # Your CSV file name
    'test_size': 0.2,
    'random_state': 42,
    'contamination': 0.1,  # 10% anomaly threshold
    'n_estimators': 100
}

print("=" * 60)
print("VIBRATION & STRAIN ML ANALYSIS - TRAINING")
print("=" * 60)

# =========================================
# STEP 1: Load Data
# =========================================
print("\n" + "=" * 60)
print("LOADING DATA")
print("=" * 60)

try:
    df = pd.read_csv(CONFIG['csv_path'])
    print(f"Data loaded: {len(df)} rows")
    print(f"\nColumns: {df.columns.tolist()}")
    print(f"\nFirst 3 rows:")
    print(df.head(3))
except FileNotFoundError:
    print(f"Error: '{CONFIG['csv_path']}' not found!")
    print("Please place your CSV file in the same directory as this script.")
    exit(1)

# =========================================
# STEP 2: Data Preprocessing
# =========================================
print("\n" + "=" * 60)
print("DATA PREPROCESSING")
print("=" * 60)

# Rename columns if needed
column_mapping = {
    'Timestamp': 'timestamp',
    'Motor Level': 'motor_level',
    'Motor PWM': 'motor_pwm',
    'Medium Count': 'medium_count',
    'Strong Count': 'strong_count',
    'Max Deviation': 'max_deviation',
    'Baseline': 'baseline',
    'Avg Strain': 'avg_strain',
    'Max Strain': 'max_strain',
    'Min Strain': 'min_strain'
}

# Rename columns that exist
for old_name, new_name in column_mapping.items():
    if old_name in df.columns:
        df.rename(columns={old_name: new_name}, inplace=True)

# Convert timestamp if present
if 'timestamp' in df.columns:
    df['timestamp'] = pd.to_datetime(df['timestamp'], errors='coerce')

# Handle missing values
print(f"Missing values before: {df.isnull().sum().sum()}")
df.fillna(0, inplace=True)
print(f"Missing values after: {df.isnull().sum().sum()}")

# Feature Engineering
if 'medium_count' in df.columns and 'strong_count' in df.columns:
    df['total_vibrations'] = df['medium_count'] + df['strong_count']
    print("Created feature: total_vibrations")

if 'strong_count' in df.columns and 'total_vibrations' in df.columns:
    df['intensity_ratio'] = df['strong_count'] / (df['total_vibrations'] + 1)
    print("Created feature: intensity_ratio")

print("Preprocessing complete")

# =========================================
# STEP 3: Exploratory Data Analysis (EDA)
# =========================================
print("\n" + "=" * 60)
print("EXPLORATORY DATA ANALYSIS")
print("=" * 60)

print("\nStatistical Summary:")
print(df.describe())

# Save visualizations
fig, axes = plt.subplots(2, 2, figsize=(15, 10))
fig.suptitle('Vibration Data Analysis', fontsize=16, fontweight='bold')

# Plot 1: Motor Level Distribution
if 'motor_level' in df.columns:
    df['motor_level'].value_counts().plot(kind='bar', ax=axes[0, 0], color='steelblue')
    axes[0, 0].set_title('Motor Level Distribution')
    axes[0, 0].set_xlabel('Motor Level')
    axes[0, 0].set_ylabel('Count')

# Plot 2: Strain over time
if 'avg_strain' in df.columns:
    axes[0, 1].plot(df['avg_strain'], linewidth=1, color='orange')
    axes[0, 1].set_title('Average Strain Over Time')
    axes[0, 1].set_xlabel('Sample')
    axes[0, 1].set_ylabel('Strain')

# Plot 3: Vibration Events
if 'motor_level' in df.columns and 'total_vibrations' in df.columns:
    df.groupby('motor_level')['total_vibrations'].sum().plot(kind='bar', ax=axes[1, 0], color='crimson')
    axes[1, 0].set_title('Total Vibrations by Motor Level')
    axes[1, 0].set_xlabel('Motor Level')
    axes[1, 0].set_ylabel('Total Vibrations')

# Plot 4: Correlation Heatmap
numeric_cols = df.select_dtypes(include=[np.number]).columns
if len(numeric_cols) > 2:
    correlation = df[numeric_cols].corr()
    sns.heatmap(correlation, annot=True, fmt='.2f', ax=axes[1, 1], cmap='coolwarm')
    axes[1, 1].set_title('Feature Correlation Heatmap')

plt.tight_layout()
plt.savefig('plots/eda_analysis.png', dpi=300, bbox_inches='tight')
print("EDA plots saved to 'plots/eda_analysis.png'")
plt.show()

# =========================================
# STEP 4: MODEL 1 - ANOMALY DETECTION
# =========================================
print("\n" + "=" * 60)
print("MODEL 1: ANOMALY DETECTION (ISOLATION FOREST)")
print("=" * 60)

# Select features for anomaly detection
anomaly_features = []
if 'avg_strain' in df.columns:
    anomaly_features.append('avg_strain')
if 'max_deviation' in df.columns:
    anomaly_features.append('max_deviation')
if 'total_vibrations' in df.columns:
    anomaly_features.append('total_vibrations')
if 'intensity_ratio' in df.columns:
    anomaly_features.append('intensity_ratio')

print(f"Features used: {anomaly_features}")

if len(anomaly_features) > 0:
    X_anomaly = df[anomaly_features].values

    print("\nTraining Isolation Forest...")
    print(f"  - Contamination: {CONFIG['contamination']}")
    print(f"  - Random State: {CONFIG['random_state']}")

    iso_forest = IsolationForest(
        contamination=CONFIG['contamination'],
        random_state=CONFIG['random_state']
    )
    iso_forest.fit(X_anomaly)

    # Make predictions
    df['anomaly'] = iso_forest.predict(X_anomaly)
    df['anomaly_score'] = iso_forest.score_samples(X_anomaly)
    df['is_anomaly'] = df['anomaly'].apply(lambda x: 'Anomaly' if x == -1 else 'Normal')

    anomaly_count = (df['anomaly'] == -1).sum()
    normal_count = (df['anomaly'] == 1).sum()

    print(f"\nTraining Complete!")
    print(f"  Normal samples: {normal_count} ({normal_count/len(df)*100:.1f}%)")
    print(f"  Anomalies detected: {anomaly_count} ({anomaly_count/len(df)*100:.1f}%)")

    model_path = 'models/crack_detector.pkl'
    joblib.dump(iso_forest, model_path)
    print(f"MODEL SAVED: {model_path}")

    # Visualize anomalies
    fig, axes = plt.subplots(1, 2, figsize=(15, 5))
    fig.suptitle('Anomaly Detection Results', fontsize=16, fontweight='bold')

    colors = ['red' if x == -1 else 'green' for x in df['anomaly']]
    axes[0].scatter(df.index, df[anomaly_features[0]], c=colors, alpha=0.6)
    axes[0].set_title(f'{anomaly_features[0]} - Anomalies in Red')
    axes[0].set_xlabel('Sample')
    axes[0].set_ylabel(anomaly_features[0])

    axes[1].hist(df['anomaly_score'], bins=50, color='steelblue', edgecolor='black')
    axes[1].set_title('Anomaly Score Distribution')
    axes[1].set_xlabel('Anomaly Score')
    axes[1].set_ylabel('Frequency')
    axes[1].axvline(df['anomaly_score'].mean(), color='red', linestyle='--', label='Mean')
    axes[1].legend()

    plt.tight_layout()
    plt.savefig('plots/anomaly_detection.png', dpi=300, bbox_inches='tight')
    print("Anomaly plots saved to 'plots/anomaly_detection.png'")
    plt.show()

    print("\nSample Anomalous Data Points:")
    anomaly_cols = ['timestamp'] + anomaly_features if 'timestamp' in df.columns else anomaly_features
    print(df[df['anomaly'] == -1][anomaly_cols].head(10))
else:
    print("Not enough features for anomaly detection")
    iso_forest = None

# =========================================
# STEP 5: MODEL 2 - CLASSIFICATION (Optional)
# =========================================
print("\n" + "=" * 60)
print("MODEL 2: MOTOR LEVEL CLASSIFICATION")
print("=" * 60)

scaler = None
rf_model = None

if 'motor_level' in df.columns and len(anomaly_features) > 0:
    print("Training classification model...")

    X = df[anomaly_features].values
    y = df['motor_level'].astype(str).values

    le = LabelEncoder()
    y_encoded = le.fit_transform(y)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y_encoded,
        test_size=CONFIG['test_size'],
        random_state=CONFIG['random_state'],
        stratify=y_encoded
    )

    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    rf_model = RandomForestClassifier(
        n_estimators=CONFIG['n_estimators'],
        random_state=CONFIG['random_state']
    )
    rf_model.fit(X_train_scaled, y_train)

    y_pred = rf_model.predict(X_test_scaled)
    accuracy = accuracy_score(y_test, y_pred)

    print(f"\nClassification Training Complete!")
    print(f"  Accuracy: {accuracy * 100:.2f}%")

    print("\nClassification Report:")
    print(classification_report(y_test, y_pred, target_names=le.classes_))

    if scaler is not None:
        scaler_path = 'models/scaler.pkl'
        joblib.dump(scaler, scaler_path)
        print(f"SCALER SAVED: {scaler_path}")

    classifier_path = 'models/classifier.pkl'
    joblib.dump(rf_model, classifier_path)
    print(f"CLASSIFIER SAVED: {classifier_path}")

    cm = confusion_matrix(y_test, y_pred)
    plt.figure(figsize=(8, 6))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues',
                xticklabels=le.classes_, yticklabels=le.classes_)
    plt.title('Motor Level Prediction - Confusion Matrix')
    plt.xlabel('Predicted')
    plt.ylabel('Actual')
    plt.tight_layout()
    plt.savefig('plots/confusion_matrix.png', dpi=300, bbox_inches='tight')
    print("Confusion matrix saved to 'plots/confusion_matrix.png'")
    plt.show()

    feature_importance = pd.DataFrame({
        'feature': anomaly_features,
        'importance': rf_model.feature_importances_
    }).sort_values('importance', ascending=False)

    print("\nFeature Importance:")
    print(feature_importance)

    plt.figure(figsize=(10, 6))
    plt.barh(feature_importance['feature'], feature_importance['importance'], color='teal')
    plt.xlabel('Importance')
    plt.title('Feature Importance for Motor Level Prediction')
    plt.tight_layout()
    plt.savefig('plots/feature_importance.png', dpi=300, bbox_inches='tight')
    print("Feature importance saved to 'plots/feature_importance.png'")
    plt.show()
else:
    print("Motor level data not available for classification")

# =========================================
# STEP 6: SAVE PROCESSED DATA
# =========================================
print("\n" + "=" * 60)
print("SAVING RESULTS")
print("=" * 60)

output_file = 'vibration_analysis_results.csv'
df.to_csv(output_file, index=False)
print(f"Processed data saved to: {output_file}")

# =========================================
# STEP 7: SUMMARY & NEXT STEPS
# =========================================
print("\n" + "=" * 60)
print("TRAINING COMPLETE!")
print("=" * 60)

print("\nModels Saved:")
if iso_forest is not None:
    print("  models/crack_detector.pkl (Anomaly Detection)")
if scaler is not None:
    print("  models/scaler.pkl (Feature Scaler)")
if rf_model is not None:
    print("  models/classifier.pkl (Motor Level Classifier)")

print("\nVisualizations Saved:")
print("  plots/eda_analysis.png")
if iso_forest is not None:
    print("  plots/anomaly_detection.png")
if rf_model is not None:
    print("  plots/confusion_matrix.png")
    print("  plots/feature_importance.png")

print("\nNext Steps:")
print("  1. Review the plots in the 'plots' folder")
print("  2. Check model performance metrics above")
print("  3. Run the real-time detection script:")
print("     python realtime_crack_detector.py")

print("\n" + "=" * 60)
print("Ready for Real-time Crack Detection!")
print("=" * 60)
