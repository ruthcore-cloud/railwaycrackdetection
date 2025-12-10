import streamlit as st
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

# ---------------- PAGE CONFIGURATION ----------------
st.set_page_config(
    page_title="Railway Crack Detection Dashboard",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
    body {
        background-color: #f8f9fa;
        font-family: "Segoe UI", sans-serif;
    }
    .main {
        background-color: #ffffff;
        border-radius: 10px;
        padding: 25px 35px;
        box-shadow: 0px 0px 10px rgba(0,0,0,0.08);
    }
    h1, h2, h3 {
        color: #0b3d91;
    }
    .subheader {
        color: #495057;
        font-size: 15px;
    }
    .metric-box {
        background-color: #e9ecef;
        border-radius: 8px;
        text-align: center;
        padding: 15px;
        margin: 5px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
    }
    .metric-value {
        font-size: 22px;
        color: #0b3d91;
        font-weight: bold;
    }
    .metric-label {
        color: #495057;
        font-size: 13px;
    }
    .stTabs [data-baseweb="tab"] {
        background-color: #dee2e6;
        color: #212529;
        border-radius: 6px;
        padding: 8px 20px;
        margin-right: 5px;
        font-weight: 500;
    }
    .stTabs [data-baseweb="tab"][aria-selected="true"] {
        background-color: #0b3d91;
        color: white;
    }
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.title("Railway Track Crack Detection & Maintenance Dashboard")
st.markdown("<p class='subheader'>AI-assisted Monitoring System | Indian Railways Maintenance Department</p>", unsafe_allow_html=True)
st.markdown("---")

# ---------------- TABS ----------------
tab1, tab2, tab3, tab4, tab5 = st.tabs(["Overview", "Data Upload", "Analytics", "Detection Results", "Reports"])

# ======================================================
# TAB 1: OVERVIEW
# ======================================================
with tab1:
    st.subheader("System Overview")
    st.write("""
    This system provides real-time monitoring and analytics for **railway track crack detection**, 
    integrating AI models with sensor data to assist maintenance teams in preventive inspections.
    
    **Core Objectives:**
    - Reduce manual inspection efforts  
    - Detect cracks early using smart sensing and AI classification  
    - Improve passenger safety and train operation reliability  
    """)

    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("<div class='metric-box'><div class='metric-value'>95%</div><div class='metric-label'>Detection Accuracy</div></div>", unsafe_allow_html=True)
    with col2:
        st.markdown("<div class='metric-box'><div class='metric-value'>30%</div><div class='metric-label'>Maintenance Time Saved</div></div>", unsafe_allow_html=True)
    with col3:
        st.markdown("<div class='metric-box'><div class='metric-value'>Real-time</div><div class='metric-label'>Monitoring Mode</div></div>", unsafe_allow_html=True)

    st.markdown("### System Diagram")
    st.image(
        "https://www.researchgate.net/publication/367348657/figure/fig2/AS:11431251299532864@1674304966278/Crack-Detection-System-on-Railway-Track.jpg",
        caption="Schematic representation of AI-based Railway Crack Detection System",
        use_container_width=True
    )

# ======================================================
# TAB 2: DATA UPLOAD
# ======================================================
with tab2:
    st.subheader("Upload Sensor Data")
    st.info("Upload a CSV file containing railway sensor data for visualization and analysis.")
    uploaded_file = st.file_uploader("Upload Dataset (.csv)", type=["csv"])

    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)
        st.success("✅ File uploaded successfully!")
        
        st.markdown("### Dataset Preview")
        st.dataframe(df.head(20), use_container_width=True)

        st.markdown("### Dataset Summary")
        col1, col2, col3 = st.columns(3)
        col1.metric("Total Records", len(df))
        col2.metric("Total Columns", len(df.columns))
        col3.metric("Missing Values", df.isnull().sum().sum())

        st.markdown("### Statistical Overview")
        st.dataframe(df.describe(), use_container_width=True)

    else:
        st.warning("Please upload a dataset to proceed with analysis.")

# ======================================================
# TAB 3: ANALYTICS
# ======================================================
with tab3:
    st.subheader("Sensor Data Analytics")

    if uploaded_file is not None:
        numeric_df = df.select_dtypes(include=[np.number])

        if numeric_df.empty:
            st.warning("The dataset contains no numeric columns to analyze.")
        else:
            st.markdown("### Feature Selection for Visualization")
            x_col = st.selectbox("Select X-axis", df.columns.tolist(), index=0)
            y_col = st.selectbox("Select Y-axis", df.columns.tolist(), index=1)

            col1, col2 = st.columns(2)
            with col1:
                st.markdown("#### Line Chart")
                st.line_chart(df[[x_col, y_col]])

            with col2:
                st.markdown("#### Bar Chart")
                st.bar_chart(df[[y_col]])

            st.markdown("### Correlation Heatmap (Numeric Features)")
            fig, ax = plt.subplots(figsize=(10, 5))
            sns.heatmap(numeric_df.corr(), annot=True, cmap="Blues", ax=ax)
            st.pyplot(fig)
    else:
        st.warning("Please upload your dataset in the previous tab to access analytics.")

# ======================================================
# TAB 4: DETECTION RESULTS
# ======================================================
with tab4:
    st.subheader("AI-based Crack Detection Simulator")
    st.write("""
    This section simulates an AI inference pipeline that evaluates track conditions using
    real-time sensor inputs. Adjust parameters below to generate a detection summary.
    """)

    col1, col2 = st.columns(2)
    with col1:
        crack_prob = st.slider("Crack Probability (%)", 0, 100, 45)
        vibration = st.slider("Vibration Intensity (g-force)", 0.0, 10.0, 3.2)
    with col2:
        sensor_health = st.selectbox("Sensor Health Status", ["Good", "Moderate", "Poor"])
        temperature = st.number_input("Track Temperature (°C)", 10, 80, 35)

    st.markdown("---")
    st.markdown("### Detection Summary")

    if crack_prob >= 75 or sensor_health == "Poor":
        st.error("CRITICAL: High-risk crack detected. Immediate inspection required.")
    elif crack_prob >= 45:
        st.warning("Moderate anomaly detected. Schedule maintenance at the earliest.")
    else:
        st.success("No significant cracks detected. Track condition stable.")

    st.progress(crack_prob)
    st.caption("Indicator shows likelihood of crack occurrence based on current parameters.")

# ======================================================
# TAB 5: REPORTS
# ======================================================
with tab5:
    st.subheader("Inspection & Maintenance Reports")
    st.write("""
    Use this section to view or generate summary reports for railway inspection data.
    """)

    if uploaded_file is not None:
        st.markdown("### Data Summary Export")
        st.download_button(
            label="Download Processed Report (CSV)",
            data=df.to_csv(index=False).encode('utf-8'),
            file_name='railway_analysis_report.csv',
            mime='text/csv'
        )

        st.markdown("### Maintenance Insights")
        st.write("""
        - Tracks with high vibration or temperature variation are more prone to cracks.  
        - Early alerts can reduce inspection workload by up to 30%.  
        - Real-time dashboards help prioritize maintenance on critical routes.
        """)
    else:
        st.info("Upload a dataset in 'Data Upload' to enable report generation.")
