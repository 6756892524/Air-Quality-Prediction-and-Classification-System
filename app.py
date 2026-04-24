"""
🌍 Air Quality Monitoring System
Professional Real-time AQI Prediction Dashboard with Modern UI
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from datetime import datetime
import time

# Import custom modules
from predict import PredictionPipeline
from precautions import AQICategory, HealthPrecautionsEngine, QuickHealthTips, PollutantHealthEffects


#BUILT-IN SAMPLE DATA (No External API Required)


def get_sample_data_delhi():
    """Get sample data for moderate pollution scenario"""
    return {
        'PM2.5': 150.5,
        'PM10': 200.3,
        'NO2': 85.2,
        'SO2': 15.4,
        'CO': 1.8,
        'Ozone': 45.6
    }

def get_sample_data_good():
    """Get sample good air quality data"""
    return {
        'PM2.5': 15.5,
        'PM10': 25.3,
        'NO2': 25.2,
        'SO2': 5.4,
        'CO': 0.5,
        'Ozone': 25.6
    }

def get_sample_data_severe():
    """Get sample severe air quality data"""
    return {
        'PM2.5': 450.5,
        'PM10': 500.3,
        'NO2': 200.2,
        'SO2': 80.4,
        'CO': 5.8,
        'Ozone': 150.6
    }

# app ka title, icon , layout set karega..

st.set_page_config(
    page_title="Air Quality Monitoring",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Hide sidebar completely
st.markdown("""
    <style>
        [data-testid="collapsedControl"] {display: none}
    </style>
""", unsafe_allow_html=True)

#tect+html+css show krne ke liye... ui design bnayega ye sb
st.markdown("""
<style>
    /* ===== GLOBAL STYLES ===== */
    * {
        margin: 0;
        padding: 0;
        box-sizing: border-box;
    }
    
    /* Main App Background - Soft Light Blue Gradient */
    .stApp {
        background: linear-gradient(135deg, #F5F9FF 0%, #FFFFFF 50%, #F0F8FF 100%);
    }
    
    body {
        background: linear-gradient(135deg, #F5F9FF 0%, #FFFFFF 50%, #F0F8FF 100%);
        font-family: 'Segoe UI', 'Helvetica Neue', sans-serif !important;
        color: #2C3E50;
    }
    
    /* Remove Streamlit defaults */
    #MainMenu {display: none !important;}
    footer {display: none !important;}
    .viewerBadge_container__1QSob {display: none !important;}
    .stDeployButton_container__1aB0D {display: none !important;}
    [data-testid="stAppViewContainer"] > .stPadding {padding: 2rem 3rem !important;}
    
    /* Main Container */
    .main {
        max-width: 100% !important;
        padding: 0 !important;
    }
    
    /* ===== TYPOGRAPHY ===== */
    h1, h2, h3, h4, h5, h6 { font-family: 'Segoe UI', sans-serif !important; }
    
    h1 {
        color: #0D47A1 !important;
        font-weight: 900 !important;
        font-size: 3.2rem !important;
        text-align: center !important;
        margin: 0 0 0.8rem 0 !important;
        text-shadow: 0 2px 8px rgba(13, 71, 161, 0.1);
        letter-spacing: -0.5px !important;
    }
    
    h2 {
        color: #1565C0 !important;
        font-weight: 800 !important;
        font-size: 1.8rem !important;
        margin: 2.5rem 0 1.5rem 0 !important;
        display: flex !important;
        align-items: center !important;
        gap: 0.8rem !important;
        padding-bottom: 0.8rem !important;
        border-bottom: 3px solid #E3F2FD !important;
    }
    
    h3 {
        color: #0D47A1 !important;
        font-weight: 700 !important;
        font-size: 1.3rem !important;
        margin: 1.2rem 0 0.8rem 0 !important;
    }
    
    h4 {
        color: #1565C0 !important;
        font-weight: 700 !important;
        font-size: 1.1rem !important;
        margin: 0.8rem 0 0.4rem 0 !important;
    }
    
    p, .stMarkdown {
        color: #424242 !important;
        font-size: 1rem !important;
        line-height: 1.7 !important;
    }
    
    /* ===== CARD STYLES ===== */
    .metric-card {
        background: linear-gradient(135deg, #FFFFFF 0%, #F8FCFE 100%);
        border-radius: 16px;
        padding: 2rem;
        margin: 1.2rem 0;
        box-shadow: 0 4px 20px rgba(13, 71, 161, 0.08);
        border: 1px solid rgba(30, 144, 255, 0.15);
        backdrop-filter: blur(10px);
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    }
    
    .metric-card:hover {
        box-shadow: 0 12px 40px rgba(13, 71, 161, 0.12);
        transform: translateY(-2px);
        border-color: rgba(30, 144, 255, 0.25);
    }
    
    /* ===== AQI MAIN DISPLAY CARD ===== */
    .aqi-main-card {
        background: linear-gradient(135deg, #FFFFFF 0%, #E3F2FD 100%);
        border-radius: 24px;
        padding: 3.5rem 2.5rem;
        margin: 2.5rem 0;
        box-shadow: 0 12px 50px rgba(13, 71, 161, 0.12);
        border: 2px solid rgba(30, 144, 255, 0.25);
        text-align: center;
        position: relative;
        overflow: hidden;
    }
    
    .aqi-main-card::before {
        content: '';
        position: absolute;
        top: -50%;
        right: -50%;
        width: 300px;
        height: 300px;
        background: radial-gradient(circle, rgba(30, 144, 255, 0.08) 0%, rgba(30, 144, 255, 0) 70%);
        border-radius: 50%;
    }
    
    .aqi-main-card::after {
        content: '';
        position: absolute;
        bottom: -30%;
        left: -30%;
        width: 200px;
        height: 200px;
        background: radial-gradient(circle, rgba(0, 150, 136, 0.05) 0%, rgba(0, 150, 136, 0) 70%);
        border-radius: 50%;
    }
    
    .aqi-value-display {
        font-size: 5.8rem !important;
        font-weight: 900 !important;
        background: linear-gradient(135deg, #0D47A1 0%, #1565C0 50%, #1976D2 100%);
        -webkit-background-clip: text !important;
        -webkit-text-fill-color: transparent !important;
        background-clip: text !important;
        margin: 1rem 0 !important;
        line-height: 1 !important;
        text-shadow: none !important;
    }
    
    .aqi-label {
        font-size: 1.4rem !important;
        color: #0D47A1 !important;
        font-weight: 800 !important;
        letter-spacing: 1px !important;
        text-transform: uppercase !important;
        margin-bottom: 0.6rem !important;
    }
    
    /* ===== STATUS BADGES ===== */
    .status-badge {
        display: inline-block;
        padding: 1.2rem 2.8rem;
        border-radius: 50px;
        font-weight: 900 !important;
        font-size: 1.3rem !important;
        margin: 1.2rem 0;
        box-shadow: 0 8px 30px rgba(0, 0, 0, 0.15);
        letter-spacing: 0.8px;
        text-transform: uppercase;
        border: none;
    }
    
    .status-good {
        background: linear-gradient(135deg, #00AA44 0%, #00DD66 100%);
        color: white !important;
    }
    
    .status-moderate {
        background: linear-gradient(135deg, #FFAA00 0%, #FFCC00 100%);
        color: #1a1a1a !important;
    }
    
    .status-poor {
        background: linear-gradient(135deg, #FF6644 0%, #FF8866 100%);
        color: white !important;
    }
    
    .status-critical {
        background: linear-gradient(135deg, #DD1111 0%, #FF3333 100%);
        color: white !important;
    }
    
    /* ===== METRIC ELEMENTS ===== */
    .metric-header {
        font-size: 0.9rem !important;
        color: #1565C0 !important;
        font-weight: 800 !important;
        text-transform: uppercase !important;
        letter-spacing: 0.8px !important;
        margin-bottom: 0.8rem !important;
    }
    
    .metric-value {
        font-size: 2.5rem !important;
        font-weight: 900 !important;
        color: #0D47A1 !important;
        margin: 0.6rem 0 !important;
        line-height: 1 !important;
    }
    
    .metric-subtext {
        font-size: 0.9rem !important;
        color: #757575 !important;
        font-weight: 600 !important;
        margin-top: 0.4rem !important;
    }
    
    /* ===== ALERT BOXES ===== */
    .alert-box {
        border-radius: 16px;
        padding: 1.8rem;
        margin: 1.8rem 0;
        border-left: 6px solid;
        display: flex;
        align-items: flex-start;
        gap: 1.2rem;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
        backdrop-filter: blur(10px);
    }
    
    .alert-critical {
        background: linear-gradient(135deg, rgba(255, 200, 200, 0.95) 0%, rgba(255, 240, 240, 0.95) 100%);
        border-left-color: #DD1111;
    }
    
    .alert-warning {
        background: linear-gradient(135deg, rgba(255, 230, 190, 0.95) 0%, rgba(255, 245, 230, 0.95) 100%);
        border-left-color: #FF8800;
    }
    
    .alert-info {
        background: linear-gradient(135deg, rgba(200, 235, 255, 0.95) 0%, rgba(230, 245, 255, 0.95) 100%);
        border-left-color: #1565C0;
    }
    
    .alert-success {
        background: linear-gradient(135deg, rgba(200, 255, 200, 0.95) 0%, rgba(230, 255, 230, 0.95) 100%);
        border-left-color: #00AA44;
    }
    
    .alert-icon {
        font-size: 2.2rem !important;
        line-height: 1 !important;
        min-width: 2.5rem;
    }
    
    .alert-content h4 {
        color: #0D47A1 !important;
        font-weight: 800 !important;
        margin: 0 0 0.6rem 0 !important;
        font-size: 1.1rem !important;
    }
    
    .alert-content p {
        color: #424242 !important;
        margin: 0 !important;
        font-size: 1rem !important;
        line-height: 1.6 !important;
        font-weight: 500 !important;
    }
    
    /* ===== BUTTONS ===== */
    .stButton > button {
        background: linear-gradient(135deg, #0D47A1 0%, #1565C0 50%, #1976D2 100%) !important;
        color: white !important;
        border: none !important;
        padding: 1rem 2.5rem !important;
        font-weight: 800 !important;
        font-size: 1.05rem !important;
        border-radius: 12px !important;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
        box-shadow: 0 6px 25px rgba(13, 71, 161, 0.3) !important;
        width: 100% !important;
        text-transform: uppercase !important;
        letter-spacing: 0.5px !important;
    }
    
    .stButton > button:hover {
        background: linear-gradient(135deg, #0A2E6E 0%, #0F467A 50%, #0E5FB8 100%) !important;
        box-shadow: 0 10px 35px rgba(13, 71, 161, 0.4) !important;
        transform: translateY(-2px) !important;
    }
    
    .stButton > button:active {
        transform: translateY(0) !important;
    }
    
    /* ===== RADIO BUTTONS ===== */
    .stRadio > label {
        color: #1565C0 !important;
        font-weight: 700 !important;
        font-size: 1rem !important;
    }
    
    .stRadio > div {
        gap: 2rem !important;
    }
    
    /* ===== SLIDERS ===== */
    .stSlider {
        padding: 1.2rem 0 !important;
    }
    
    .stSlider > div > div > div > div {
        color: #1565C0 !important;
        font-weight: 700 !important;
    }
    
    /* ===== EXPANDERS ===== */
    .streamlit-expanderHeader {
        background-color: #F0F7FF !important;
        border-radius: 12px !important;
        padding: 0.8rem 1.2rem !important;
    }
    
    .streamlit-expanderHeader:hover {
        background-color: #E3F2FD !important;
    }
    
    /* ===== TABLES ===== */
    .stDataFrame {
        width: 100% !important;
    }
    
    .stDataFrame th {
        background: linear-gradient(135deg, #0D47A1 0%, #1565C0 100%) !important;
        color: white !important;
        padding: 1rem !important;
        font-weight: 800 !important;
        text-align: center !important;
        font-size: 0.95rem !important;
    }
    
    .stDataFrame td {
        padding: 1rem !important;
        color: #424242 !important;
        text-align: center !important;
        font-weight: 500 !important;
        border-bottom: 1px solid #E3F2FD !important;
    }
    
    .stDataFrame tr:hover {
        background-color: rgba(30, 144, 255, 0.08) !important;
    }
    
    /* ===== INFO BOX ===== */
    .info-box {
        background: linear-gradient(135deg, rgba(230, 242, 255, 0.8) 0%, rgba(200, 235, 255, 0.8) 100%);
        border-radius: 12px;
        padding: 1rem;
        margin: 0.8rem 0;
        border-left: 4px solid #1565C0;
        font-size: 0.95rem !important;
        color: #333 !important;
        line-height: 1.6;
    }
    
    .info-box > p {
        margin: 0 !important;
    }
    
    /* ===== DIVIDER ===== */
    hr {
        border: none !important;
        height: 2px;
        background: linear-gradient(90deg, transparent, rgba(30, 144, 255, 0.2), transparent) !important;
        margin: 2.5rem 0 !important;
    }
    
    /* ===== TABS STYLING ===== */
    .stTabs [data-baseweb="tab-list"] {
        gap: 1rem !important;
    }
    
    .stTabs [data-baseweb="tab"] {
        padding: 1rem 1.8rem !important;
        font-weight: 700 !important;
        color: #1565C0 !important;
        border-radius: 10px 10px 0 0 !important;
    }
    
    /* ===== RESPONSIVE DESIGN ===== */
    @media (max-width: 1400px) {
        h1 { font-size: 2.8rem !important; }
        h2 { font-size: 1.6rem !important; }
        .aqi-value-display { font-size: 5rem !important; }
        .metric-value { font-size: 2.2rem !important; }
        .aqi-main-card { padding: 2.8rem 2rem !important; }
    }
    
    @media (max-width: 1024px) {
        h1 { font-size: 2.4rem !important; }
        h2 { font-size: 1.4rem !important; }
        .aqi-value-display { font-size: 4.2rem !important; }
        .metric-value { font-size: 2rem !important; }
        .aqi-main-card { padding: 2.4rem 1.8rem !important; }
        [data-testid="stAppViewContainer"] > .stPadding { padding: 1.5rem 2rem !important; }
    }
    
    @media (max-width: 768px) {
        h1 { font-size: 2rem !important; }
        h2 { font-size: 1.2rem !important; }
        .aqi-value-display { font-size: 3.5rem !important; }
        .status-badge { padding: 0.9rem 2rem !important; font-size: 1.1rem !important; }
        .metric-value { font-size: 1.8rem !important; }
        .aqi-main-card { padding: 2rem 1.5rem !important; }
        .metric-card { padding: 1.5rem !important; }
        [data-testid="stAppViewContainer"] > .stPadding { padding: 1rem 1.5rem !important; }
        .alert-box { padding: 1.4rem !important; gap: 0.8rem !important; }
        .alert-icon { font-size: 1.8rem !important; }
    }
    
    @media (max-width: 480px) {
        h1 { font-size: 1.6rem !important; }
        h2 { font-size: 1rem !important; }
        .aqi-value-display { font-size: 2.8rem !important; }
        .status-badge { padding: 0.8rem 1.5rem !important; font-size: 0.95rem !important; }
        .metric-value { font-size: 1.5rem !important; }
        .aqi-main-card { padding: 1.5rem 1rem !important; }
        .metric-card { padding: 1.2rem !important; }
        [data-testid="stAppViewContainer"] > .stPadding { padding: 0.8rem 1rem !important; }
    }
    
    /* ===== SCROLLBAR ===== */
    ::-webkit-scrollbar {
        width: 10px;
        height: 10px;
    }
    
    ::-webkit-scrollbar-track {
        background: #F5F9FF;
    }
    
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(180deg, #1565C0, #1976D2);
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: linear-gradient(180deg, #0D47A1, #1565C0);
    }
</style>
""", unsafe_allow_html=True)

# ============================================================
# MAIN APPLICATION
# ============================================================

def main():
    # Initialize session state
    if "prediction_result" not in st.session_state:
        st.session_state.prediction_result = None
    if "input_data" not in st.session_state:
        st.session_state.input_data = None
    if "prediction_pipeline" not in st.session_state:
        st.session_state.prediction_pipeline = PredictionPipeline()
    
    # ===== HEADER =====
    st.markdown("""
        <div style="text-align: center; padding: 2.5rem 1rem 1.5rem 1rem; background: linear-gradient(135deg, rgba(13, 71, 161, 0.03) 0%, rgba(30, 144, 255, 0.05) 100%); border-radius: 20px; margin-bottom: 2rem; border: 1px solid rgba(30, 144, 255, 0.1);">
            <h1 style="margin-bottom: 0.8rem !important;">🌍 Air Quality Monitoring</h1>
            <p style="color: #1565C0; font-size: 1.1rem; font-weight: 700; margin: 0.6rem 0 0 0; letter-spacing: 0.3px;">
                Real-time AQI Prediction & Health Guidance System
            </p>
            <p style="color: #757575; font-size: 0.95rem; margin: 0.6rem 0 0 0; font-weight: 500;">
                📅 """ + datetime.now().strftime("%B %d, %Y") + """ • ⏰ """ + datetime.now().strftime("%H:%M:%S") + """
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    # ===== INPUT SECTION =====
    st.markdown("\n")
    st.markdown("<h2>📊 Air Quality Data Input</h2>", unsafe_allow_html=True)
    st.markdown("""
        <p style="color: #757575; margin-bottom: 1.5rem; font-size: 1rem;">
            Choose your preferred input method and provide pollutant concentration data
        </p>
    """, unsafe_allow_html=True)
    
    input_method = st.radio(  #user se option choose krwana... like manual input lena...
        "Select Input Method:",
        ["📝 Manual Input", "📋 Sample Data"],
        horizontal=True,
        label_visibility="collapsed"
    )
    
    if "Manual" in input_method:
        input_data = get_manual_input()
    else:
        input_data = get_sample_data()
    
    st.markdown("---")
    
    # ===== PREDICTION BUTTON =====
    st.markdown("<h2>🔮 Generate Prediction</h2>", unsafe_allow_html=True)
    st.markdown("""
        <p style="color: #757575; margin-bottom: 1.5rem; font-size: 1rem;">
            Click the button below to analyze your air quality data and get personalized health recommendations
        </p>
    """, unsafe_allow_html=True)
    #slider=numeric input lena (range me );
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2: #action trigger krna...
        if st.button("🚀 PREDICT AIR QUALITY", key="predict", use_container_width=True, width='stretch'):
            if input_data and all(v is not None for v in input_data.values()):
                with st.spinner("🔄 Analyzing air quality data..."):
                    time.sleep(0.5)
                    result = st.session_state.prediction_pipeline.predict(input_data)
                    if result["success"]:
                        st.session_state.prediction_result = result
                        st.session_state.input_data = input_data
                        st.rerun()
                    else:
                        st.error(f"❌ Prediction Error: {result['error']}")
            else:
                st.error("❌ Please provide all pollutant values before predicting")
    
    # data temporairly store krna ho toh use this one fxn
    if st.session_state.prediction_result:
        display_results(st.session_state.prediction_result, st.session_state.input_data)


def get_manual_input():
    """Manual pollutant input with improved UI"""
    st.markdown("""
        <div class="metric-card">
            <h3 style="margin-top: 0; color: #0D47A1 !important;">📊 Enter Pollutant Concentrations</h3>
            <p style="color: #757575; margin-bottom: 1.5rem; font-size: 0.95rem; font-weight: 500;">
                Adjust the sliders below to set pollution levels (use realistic values based on your area)
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    pollutants = ["PM2.5", "PM10", "Nitrogen Dioxide", "Sulfur Dioxide", "Carbon Monoxide", "Ozone"]
    units = ["µg/m³", "µg/m³", "µg/m³", "µg/m³", "mg/m³", "µg/m³"]
    defaults = [50, 100, 30, 20, 0.5, 50]
    keys = ["PM2.5", "PM10", "NO2", "SO2", "CO", "Ozone"]
    
    input_data = {}
    cols = st.columns(2)  #layout design and screen ko devide krna...
    
    for i, (pollutant, unit, default, key) in enumerate(zip(pollutants, units, defaults, keys)):
        with cols[i % 2]:
            value = st.slider(
                f"Adjust {pollutant} level",
                min_value=0.0,
                max_value=500.0 if key != "CO" else 10.0,
                value=float(default),
                step=1.0 if key != "CO" else 0.1,
                label_visibility="collapsed",
                key=f"slider_{key}"
            )
            
            # Status indicator with colors
            if key == "CO":
                is_safe = value <= 2.0
                level = "🟢 Safe" if is_safe else ("🟡 Moderate" if value <= 5.0 else "🔴 High")
                color = "#00AA44" if is_safe else ("#FFAA00" if value <= 5.0 else "#FF0000")
            else:
                is_safe = value <= 100
                level = "🟢 Safe" if is_safe else ("🟡 Moderate" if value <= 300 else "🔴 High")
                color = "#00AA44" if is_safe else ("#FFAA00" if value <= 300 else "#FF0000")
            
            input_data[key] = value
            
            st.markdown(f"""
                <div style="background: linear-gradient(135deg, rgba(255, 255, 255, 0.5) 0%, rgba(248, 252, 254, 0.5) 100%); 
                            border-radius: 12px; padding: 1rem; margin: 0.8rem 0; border: 1px solid rgba(30, 144, 255, 0.1);">
                    <div style="font-weight: 700; color: #1565C0; font-size: 1rem; margin-bottom: 0.6rem;">🎚️ {pollutant}</div>
                    <div style="display: flex; justify-content: space-between; align-items: center; margin-top: 0.6rem; padding-top: 0.8rem; border-top: 1px solid rgba(30, 144, 255, 0.1);">
                        <span style="font-size: 0.9rem; color: #757575; font-weight: 600;">{unit}</span>
                        <span style="font-weight: 800; color: {color}; font-size: 1rem;">{value:.1f} • {level}</span>
                    </div>
                </div>
            """, unsafe_allow_html=True)
    
    return input_data


def get_sample_data():
    """Sample data selection with beautiful UI"""
    st.markdown("""
        <div class="metric-card">
            <h3 style="margin-top: 0; color: #0D47A1 !important;">🎯 Choose a Sample Scenario</h3>
            <p style="color: #757575; margin-bottom: 1.5rem; font-size: 0.95rem; font-weight: 500;">
                Select a predefined air quality scenario to test the system
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3, gap="large")
    
    with col1:
        if st.button("❄️  GOOD AIR", use_container_width=True, width='stretch', key="btn_good"):
            st.session_state.sample_choice = "good"
    with col2:
        if st.button("😐  MODERATE AIR", use_container_width=True, width='stretch', key="btn_moderate"):
            st.session_state.sample_choice = "moderate"
    with col3:
        if st.button("🔥  SEVERE AIR", use_container_width=True, width='stretch', key="btn_severe"):
            st.session_state.sample_choice = "severe"
    
    choice = st.session_state.get("sample_choice", "moderate")
    
    if choice == "good":
        data = get_sample_data_good()
        scenario_name = "Good Air Quality"
        emoji = "❄️"
        color = "#00AA44"
        description = "Perfect conditions for outdoor activities"
    elif choice == "severe":
        data = get_sample_data_severe()
        scenario_name = "Severe Pollution"
        emoji = "🔥"
        color = "#FF0000"
        description = "Hazardous conditions - avoid outdoor activities"
    else:
        data = get_sample_data_delhi()
        scenario_name = "Moderate Pollution"
        emoji = "😐"
        color = "#FFAA00"
        description = "Sensitive groups should limit outdoor activities"
    
    st.markdown(f"""
        <div style="text-align: center; margin: 1.8rem 0; padding: 1.4rem; background: linear-gradient(135deg, rgba(205, 92, 92, 0.08) 0%, rgba(205, 92, 92, 0.03) 100%); border-radius: 16px; border: 2px solid {color}40;">
            <p style="font-size: 1.3rem; font-weight: 900; color: {color}; margin: 0 0 0.4rem 0;">{emoji} {scenario_name}</p>
            <p style="font-size: 0.95rem; color: #757575; margin: 0">{description}</p>
        </div>
    """, unsafe_allow_html=True)
    
    # Display data in grid
    st.markdown("""
        <div style="margin-top: 1.5rem; margin-bottom: 1rem;">
            <p style="font-weight: 700; color: #1565C0; font-size: 0.9rem; text-transform: uppercase; letter-spacing: 0.5px; margin: 0;">📊 Sample Data Breakdown</p>
        </div>
    """, unsafe_allow_html=True)
    
    cols = st.columns(3, gap="medium")
    pollutant_display = []
    for i, (pollutant, value) in enumerate(data.items()):
        pollutant_display.append(f"""
        <div class="info-box">
            <div style="color: #1565C0; font-size: 0.85rem; text-transform: uppercase; font-weight: 800; letter-spacing: 0.6px; margin-bottom: 0.6rem;">{pollutant}</div>
            <div style="font-size: 1.6rem; font-weight: 900; color: #0D47A1; margin-top: 0.4rem; line-height: 1;">{value:.1f}</div>
        </div>
        """)
    
    # Render all data items in columns
    for i, (col, pollutant_html) in enumerate(zip(cols * 2, pollutant_display)):
        with col:
            st.markdown(pollutant_html, unsafe_allow_html=True)
    
    return data


def display_results(result, input_data):
    """Display results with professional layout"""
    
    aqi = result["aqi"]
    category = result["category"]
    confidence = result["confidence"]
    
    cat_info = AQICategory.get_category_info(category)
    cat_name = cat_info.get("name", "Unknown")
    
    st.markdown("---")
    st.markdown("<h2>📈 Your Air Quality Analysis</h2>", unsafe_allow_html=True)
    
    # Main AQI Display Card
    st.markdown(f"""
        <div class="aqi-main-card">
            <div class="aqi-label">🌍 Air Quality Index</div>
            <div class="aqi-value-display">{aqi:.1f}</div>
            <div class="status-badge status-{'good' if aqi < 100 else 'moderate' if aqi < 200 else 'poor' if aqi < 300 else 'critical'}">
                {cat_name.upper()}
            </div>
            <div style="color: #757575; margin-top: 1rem; font-size: 0.95rem;">
                {cat_info.get("range", "")} • Your current air quality status
            </div>
        </div>
    """, unsafe_allow_html=True)
    
    # Three metrics in row
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-header">📊 Classification</div>
                <div class="metric-value">{cat_name}</div>
                <div class="metric-subtext">{cat_info.get("range", "")}</div>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-header">🎯 Confidence Level</div>
                <div class="metric-value">{confidence*100:.0f}%</div>
                <div style="width: 100%; height: 6px; background: #E3F2FD; border-radius: 10px; margin-top: 0.8rem; overflow: hidden;">
                    <div style="width: {confidence*100}%; height: 100%; background: linear-gradient(90deg, #1565C0, #1976D2); border-radius: 10px;"></div>
                </div>
            </div>
        """, unsafe_allow_html=True)
    
    with col3:
        alert_level = HealthPrecautionsEngine.get_alert_level(aqi)
        alert_status = "🚨 CRITICAL" if alert_level == "CRITICAL" else "⚠️ HIGH" if aqi > 300 else "✓ SAFE"
        alert_color = "#FF0000" if alert_level == "CRITICAL" else ("#FFAA00" if aqi > 300 else "#00AA44")
        
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-header">🔔 Current Status</div>
                <div class="metric-value" style="color: {alert_color};">{alert_status}</div>
                <div class="metric-subtext">Real-time Assessment</div>
            </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Alert Box
    if aqi > 300:
        alert_level = HealthPrecautionsEngine.get_alert_level(aqi)
        if alert_level == "CRITICAL":
            st.markdown("""
                <div class="alert-box alert-critical">
                    <div class="alert-icon">🚨</div>
                    <div class="alert-content">
                        <h4>CRITICAL ALERT</h4>
                        <p>Air quality is extremely unhealthy. Do NOT go outside. Keep all windows and doors closed. Wear N95 masks if you must go out.</p>
                    </div>
                </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown("""
                <div class="alert-box alert-warning">
                    <div class="alert-icon">⚠️</div>
                    <div class="alert-content">
                        <h4>HIGH ALERT</h4>
                        <p>Air quality is unhealthy. Limit outdoor activities, especially for sensitive groups. Wear an N95 or P100 mask if going outside.</p>
                    </div>
                </div>
            """, unsafe_allow_html=True)
    else:
        st.markdown(f"""
            <div class="alert-box alert-success">
                <div class="alert-icon">✓</div>
                <div class="alert-content">
                    <h4>SAFE TO BREATHE</h4>
                    <p>Air quality is good. With an AQI of {aqi:.0f}, you can safely engage in outdoor activities and exercise.</p>
                </div>
            </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Health Guidance
    st.markdown("<h2>🏥 Health Precautions & Recommendations</h2>", unsafe_allow_html=True)
    
    precautions = HealthPrecautionsEngine.get_precautions(category)
    tips = QuickHealthTips.get_tips(category)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown(f"""
            <div class="metric-card">
                <h3 style="color: #0D47A1; margin-top: 0;">{precautions['level']} Air Quality</h3>
                <p style="font-size: 1rem; color: #555; margin: 0.8rem 0;"><strong>{precautions['main_message']}</strong></p>
        """, unsafe_allow_html=True)
        
        st.markdown("<h4 style='color: #1565C0; font-weight: 700; margin: 1.2rem 0 0.8rem 0; font-size: 1.1rem;'>⚡ Actions to Take:</h4>", unsafe_allow_html=True)
        
        for precaution in precautions.get("precautions", []):
            st.markdown(f"✓ **{precaution}**")
        
        st.markdown(f"""
                <div style="margin-top: 1.2rem; padding-top: 1.2rem; border-top: 2px solid #E3F2FD; color: #666; font-size: 0.95rem;">
                    {precautions['general_info']}
                </div>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
            <div class="metric-card">
                <h3 style="color: #0D47A1; margin-top: 0;">💡 Quick Health Tips</h3>
        """, unsafe_allow_html=True)
        
        for tip in tips:
            st.markdown(f"""
                <div class="info-box" style="margin: 0.8rem 0; padding: 0.8rem; background: #E3F2FD; border-left: 4px solid #1565C0; border-radius: 4px;">
                    {tip}
                </div>
            """, unsafe_allow_html=True)
        
        st.markdown("</div>", unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Pollutant Analysis
    st.markdown("<h2>📊 Detailed Pollutant Analysis</h2>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("<h3>Pollutant Levels</h3>", unsafe_allow_html=True)
        
        pollutants_list = list(input_data.keys())
        values_list = list(input_data.values())
        
        fig = go.Figure(data=[go.Bar(
            x=pollutants_list,
            y=values_list,
            marker=dict(
                color=values_list,
                colorscale=["#00AA44", "#FFAA00", "#FF6644", "#FF0000"],
                showscale=False,
                line=dict(color="#0D47A1", width=0)
            ),
            text=[f"{v:.1f}" for v in values_list],
            textposition="outside",
            hovertemplate="<b>%{x}</b><br>Level: %{y:.1f}<extra></extra>"
        )])
        
        fig.update_layout(
            xaxis_title="",
            yaxis_title="Concentration",
            template="plotly_white",
            height=380,
            plot_bgcolor="rgba(240, 247, 255, 0.5)",
            paper_bgcolor="rgba(255, 255, 255, 0.8)",
            hovermode="x unified",
            margin=dict(l=50, r=40, t=30, b=50),
            xaxis=dict(
                tickfont=dict(size=11, color="#424242", family="Segoe UI"),
                showgrid=True,
                gridwidth=1,
                gridcolor="rgba(200, 220, 255, 0.3)",
                zeroline=False
            ),
            yaxis=dict(
                tickfont=dict(size=11, color="#424242", family="Segoe UI"),
                showgrid=True,
                gridwidth=1,
                gridcolor="rgba(200, 220, 255, 0.3)",
                zeroline=False
            ),
            font=dict(family="Segoe UI", size=11, color="#424242"),
            showlegend=False
        )
        
        st.plotly_chart(fig, use_container_width=True, width='stretch', config={"displayModeBar": False})
    
    with col2:
        st.markdown("<h3>📋 Health Effects</h3>", unsafe_allow_html=True)
        
        unsafe = PollutantHealthEffects.get_unsafe_pollutants(input_data)
        
        if unsafe:
            st.markdown("""
                <div class="alert-box alert-info">
                    <div class="alert-icon">ℹ️</div>
                    <div class="alert-content">
                        <h4>Pollutants Exceeding Safe Limits</h4>
                        <p>Some pollutants are above recommended levels. Scroll below for details.</p>
                    </div>
                </div>
            """, unsafe_allow_html=True)
            
            for pollutant in unsafe:
                info = PollutantHealthEffects.get_pollutant_info(pollutant)
                effects_text = "<br>".join([f"• {effect}" for effect in info.get("health_effects", [])])
                
                with st.expander(f"📌 {pollutant} - {info.get('name', 'Unknown')}"):
                    st.markdown(f"""
                        <div class="info-box">
                            <strong>🏥 Health Effects:</strong><br>{effects_text}<br><br>
                            <strong>✅ Safe Level:</strong> ≤ {info.get('safe_level', 'N/A')} {info.get('unit', '')}
                        </div>
                    """, unsafe_allow_html=True)
        else:
            st.markdown("""
                <div class="alert-box alert-success">
                    <div class="alert-icon">✓</div>
                    <div class="alert-content">
                        <h4>All Pollutants Within Safe Limits</h4>
                        <p>All measured pollutants are at healthy concentrations. You can safely engage in outdoor activities.</p>
                    </div>
                </div>
            """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # AQI Reference Guide
    st.markdown("<h2>📋 AQI Reference Guide</h2>", unsafe_allow_html=True)
    st.markdown("""
        <p style="color: #757575; margin-bottom: 1.5rem; font-size: 0.95rem;">
            Reference table for understanding AQI ranges and health recommendations
        </p>
    """, unsafe_allow_html=True)
    
    reference_data = pd.DataFrame({
        "🎯 AQI Range": ["0-50", "51-100", "101-200", "201-300", "301-400", "401+"],
        "📊 Category": ["Good", "Satisfactory", "Moderate", "Poor", "Very Poor", "Severe"],
        "🏥 Health Impact": ["No effect", "Slight for sensitive", "Moderate", "Unhealthy", "Very Unhealthy", "Hazardous"],
        "💡 Recommendation": ["All activities safe", "Sensitive groups limit", "Limit strenuous", "Wear mask, stay inside", "Stay indoors", "Emergency - Stay indoors"]
    })
    
    st.dataframe(reference_data, use_container_width=True, width='stretch', hide_index=True)
    
    st.markdown("---")
    
    # Footer
    st.markdown("""
        <div style="text-align: center; padding: 2rem 0; color: #757575; border-top: 1px solid #E3F2FD;">
            <p style="font-size: 0.95rem; margin: 0.5rem 0;">
                🌍 Air Quality Monitoring System • ML-Powered Real-time Analysis
            </p>
            <p style="font-size: 0.85rem; margin: 0.3rem 0;">
                Data Source: Delhi Air Quality Dataset • Last Updated: """ + datetime.now().strftime("%B %d, %Y") + """
            </p>
            <p style="font-size: 0.8rem; margin: 0; color: #999;">
                Stay informed. Protect your health. Monitor air quality.
            </p>
        </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()
#rerun()= App ko refresh karna after action nad st.plotly_chart() Application:Graphs / charts show karna
#dataframe=table format me data show hona (aqi refer table)
#error = error msg show krnaa 