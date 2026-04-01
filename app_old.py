"""
AI Air Quality Prediction Dashboard - Streamlit Application
Modern, real-time dashboard for air quality predictions with health guidance
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import time
import os
import sys

# Import custom modules
from api_fetch import AirQualityAPIfetcher, LocationPresets
from predict import PredictionPipeline
from precautions import (
    AQICategory, HealthPrecautionsEngine, QuickHealthTips, 
    PollutantHealthEffects
)


# ============== PAGE CONFIGURATION ==============
st.set_page_config(
    page_title="AI Air Quality Prediction Dashboard",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Professional CSS Styling
st.markdown("""
    <style>
        /* Root Colors */
        :root {
            --primary: #0066cc;
            --primary-color: #0000FF;
            --success: #00aa44;
            --warning: #ff9900;
            --danger: #cc0000;
        }
        
        /* Main App Background */
        .main {
            background: linear-gradient(135deg, #f5f7fa 0%, #e9ecef 100%);
        }
        
        /* Headers */
        h1 {
            color: #0066cc;
            font-weight: 700;
            font-size: 2.2rem;
            margin-bottom: 0.5rem;
        }
        
        h2 {
            color: #004499;
            font-weight: 600;
            font-size: 1.6rem;
            margin: 1.5rem 0 1rem 0;
            border-bottom: 2px solid #e8ecf1;
            padding-bottom: 0.5rem;
        }
        
        h3 {
            color: #2c3e50;
            font-weight: 600;
        }
        
        /* Metric Cards */
        .metric-card {
            background: white;
            padding: 1.5rem;
            border-radius: 12px;
            box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
            border: 1px solid #e8ecf1;
            margin: 1rem 0;
            transition: all 0.3s ease;
        }
        
        .metric-card:hover {
            box-shadow: 0 8px 16px rgba(0, 0, 0, 0.12);
            transform: translateY(-2px);
        }
        
        /* Alerts */
        .alert-critical {
            background: linear-gradient(135deg, #ffe5e5 0%, #ffcccc 100%);
            border-left: 5px solid #cc0000;
            border-radius: 8px;
            padding: 1rem 1.5rem;
            margin: 1rem 0;
            color: #660000;
            font-weight: 500;
        }
        
        .alert-high {
            background: linear-gradient(135deg, #fff5e5 0%, #ffe6cc 100%);
            border-left: 5px solid #ff9900;
            border-radius: 8px;
            padding: 1rem 1.5rem;
            margin: 1rem 0;
            color: #664400;
            font-weight: 500;
        }
        
        .alert-good {
            background: linear-gradient(135deg, #e5f5e5 0%, #ccffcc 100%);
            border-left: 5px solid #00aa44;
            border-radius: 8px;
            padding: 1rem 1.5rem;
            margin: 1rem 0;
            color: #004400;
            font-weight: 500;
        }
        
        /* Category Badge */
        .category-badge {
            display: inline-block;
            padding: 0.75rem 1.5rem;
            border-radius: 25px;
            font-weight: 700;
            font-size: 1rem;
            margin: 0.5rem 0;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
        }
        
        /* Buttons */
        .stButton > button {
            padding: 0.75rem 1.5rem;
            font-weight: 600;
            border-radius: 8px;
            background: linear-gradient(135deg, #0066cc 0%, #004499 100%);
            color: white;
            transition: all 0.3s ease;
        }
        
        .stButton > button:hover {
            background: linear-gradient(135deg, #004499 0%, #003366 100%);
            box-shadow: 0 6px 20px rgba(0, 102, 204, 0.4);
            transform: translateY(-2px);
        }
        
        /* Data Tables */
        .dataframe thead th {
            background: linear-gradient(135deg, #0066cc 0%, #004499 100%) !important;
            color: white !important;
            padding: 1rem !important;
            font-weight: 700 !important;
        }
        
        .dataframe tbody td {
            padding: 0.75rem !important;
            border-bottom: 1px solid #e8ecf1 !important;
        }
        
        .dataframe tbody tr:hover {
            background: #f5f7fa !important;
        }
        
        /* Mobile Responsive */
        @media (max-width: 768px) {
            h1 { font-size: 1.8rem; }
            h2 { font-size: 1.3rem; }
        }
    </style>
""", unsafe_allow_html=True)


# ============== SIDEBAR CONFIGURATION ==============
def setup_sidebar():
    """Setup sidebar options and configurations"""
    with st.sidebar:
        st.markdown("""
            <div style='text-align: center; padding: 1.5rem 0; border-bottom: 2px solid #e8ecf1; margin-bottom: 1.5rem;'>
                <h3 style='color: #0066cc; margin: 0; font-size: 1.3rem;'>⚙ Configuration</h3>
                <p style='color: #666; margin: 0.5rem 0 0 0; font-size: 0.9rem;'>Set your preferences</p>
            </div>
        """, unsafe_allow_html=True)
        
        # API Key input
        api_key = st.text_input(
            "OpenWeather API Key",
            type="password",
            help="Leave empty to use sample data",
            placeholder="Your API key (optional)"
        )
        
        # Input method selection
        st.markdown("**Select Data Input Method:**")
        input_method = st.radio(
            "Data Source",
            ["Manual Input", "Real-time API", "Sample Data"],
            label_visibility="collapsed"
        )
        
        # Location selection (for API method)
        if input_method == "Real-time API":
            st.markdown("**Select Location:**")
            location = st.selectbox(
                "City",
                LocationPresets.get_all_locations(),
                label_visibility="collapsed"
            )
        else:
            location = None
        
        st.markdown("---")
        st.markdown("""
            <div style='background: linear-gradient(135deg, #f5f7fa 0%, #e9ecef 100%); padding: 1rem; border-radius: 8px; text-align: center;'>
                <p style='color: #0066cc; font-weight: 600; margin: 0 0 0.5rem 0;'>Air Quality Monitoring</p>
                <p style='color: #666; font-size: 0.85rem; margin: 0;'>
                    ML-Powered Predictions<br>
                    Real-time Analysis<br>
                    Health Guidance
                </p>
            </div>
        """, unsafe_allow_html=True)
        
        return api_key, input_method, location


# ============== MAIN DASHBOARD ==============
def main():
    """Main dashboard application"""
    
    # Initialize session state
    if 'prediction_history' not in st.session_state:
        st.session_state.prediction_history = []
    if 'api_fetcher' not in st.session_state:
        st.session_state.api_fetcher = None
    if 'prediction_pipeline' not in st.session_state:
        st.session_state.prediction_pipeline = PredictionPipeline()
    
    # Setup sidebar
    api_key, input_method, location = setup_sidebar()
    
    # Header
    col1, col2 = st.columns([3, 1])
    with col1:
        st.markdown("# 🌍 Air Quality Prediction Dashboard")
        st.markdown("*Real-time AQI Monitoring & Machine Learning Health Guidance System*")
    with col2:
        st.markdown(f"⏰ **Last Updated**  \n{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    st.markdown("---")
    
    # ============== INPUT SECTION ==============
    st.markdown("## 📥 Input Pollutant Values")
    
    if input_method == "Manual Input":
        input_data = get_manual_input()
    
    elif input_method == "Real-time API":
        st.info("🌐 Fetching real-time data from OpenWeather Air Pollution API...")
        input_data = get_api_input(api_key, location)
    
    else:  # Sample Data
        sample_option = st.selectbox(
            "Select Sample Data",
            ["Delhi (Moderate)", "Good Air Quality", "Severe Pollution"]
        )
        input_data = get_sample_data(sample_option)
    
    # ============== PREDICTION BUTTON ==============
    col1, col2, col3 = st.columns([1, 1, 1])
    
    with col2:
        if st.button("🔮 Predict AQI", key="predict_btn", use_container_width=True):
            if input_data and all(input_data.values()):
                with st.spinner("🔄 Making predictions..."):
                    time.sleep(0.5)
                    result = st.session_state.prediction_pipeline.predict(input_data)
                    
                    if result['success']:
                        st.session_state.prediction_history.append({
                            'timestamp': datetime.now(),
                            'result': result
                        })
                        display_predictions(result, input_data)
                    else:
                        st.error(f"❌ Prediction Error: {result['error']}")
            else:
                st.warning("⚠️ Please provide valid input values")
    
    # ============== FOOTER ==============
    st.markdown("---")
    st.markdown("""
        <div style='text-align: center; color: #666;'>
            <p>🏥 <b>Health Guidance System</b> - Personalized recommendations based on air quality</p>
            <p><small>Powered by Machine Learning | Data Source: OpenWeather API & Historical Data</small></p>
        </div>
    """, unsafe_allow_html=True)


def get_manual_input():
    """Get manual pollutant input from user"""
    col1, col2, col3 = st.columns(3)
    
    pollutants = ['PM2.5', 'PM10', 'NO2', 'SO2', 'CO', 'Ozone']
    units = ['µg/m³', 'µg/m³', 'µg/m³', 'µg/m³', 'mg/m³', 'µg/m³']
    defaults = [50, 100, 30, 20, 0.5, 50]
    
    input_data = {}
    
    for i, (pollutant, unit, default) in enumerate(zip(pollutants, units, defaults)):
        if i % 3 == 0:
            col1, col2, col3 = st.columns(3)
        
        if i % 3 == 0:
            col = col1
        elif i % 3 == 1:
            col = col2
        else:
            col = col3
        
        with col:
            value = st.slider(
                f"{pollutant} ({unit})",
                min_value=0.0,
                max_value=500.0,
                value=float(default),
                step=5.0
            )
            input_data[pollutant] = value
    
    return input_data


def get_api_input(api_key, location):
    """Get input from real-time API"""
    if not location:
        st.warning("Please select a location")
        return None
    
    coords = LocationPresets.get_coordinates(location)
    if not coords:
        st.error("Location not found")
        return None
    
    fetcher = AirQualityAPIfetcher(api_key)
    pollutants = fetcher.fetch_air_quality(coords[0], coords[1])
    
    if pollutants is None:
        st.warning(f"⚠️ Could not fetch real-time data for {location}. Using fallback data.")
        pollutants = fetcher.get_sample_data_delhi()
    
    # Display fetched data
    col1, col2, col3 = st.columns(3)
    for i, (pollutant, value) in enumerate(pollutants.items()):
        if i % 3 == 0:
            col = col1
        elif i % 3 == 1:
            col = col2
        else:
            col = col3
        
        with col:
            if value is not None:
                st.metric(f"{pollutant}", f"{value:.1f}")
            else:
                st.metric(f"{pollutant}", "N/A")
    
    return pollutants


def get_sample_data(option):
    """Get sample data based on selection"""
    fetcher = AirQualityAPIfetcher()
    
    if option == "Delhi (Moderate)":
        data = fetcher.get_sample_data_delhi()
    elif option == "Good Air Quality":
        data = fetcher.get_sample_data_good()
    else:  # Severe
        data = fetcher.get_sample_data_severe()
    
    for i, (pollutant, value) in enumerate(data.items()):
        col1, col2, col3 = st.columns(3)
        if i % 3 == 0:
            col = col1
        elif i % 3 == 1:
            col = col2
        else:
            col = col3
        
        with col:
            st.metric(f"{pollutant}", f"{value:.1f}")
    
    return data


def display_predictions(result, input_data):
    """Display prediction results with visualizations"""
    
    aqi = result['aqi']
    category_id = result['category']
    confidence = result['confidence']
    
    category_info = AQICategory.get_category_info(category_id)
    category_name = category_info.get('name', 'Unknown')
    category_color = category_info.get('color', '#CCCCCC')
    
    # ============== RESULTS SECTION ==============
    st.markdown("## 📈 Prediction Results")
    
    # Main AQI Display
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown(f"""
        <div style="background-color: {category_color}; padding: 30px; border-radius: 15px; text-align: center;">
            <h2 style="color: white; margin: 0;">AQI</h2>
            <h1 style="color: white; margin: 10px 0;">{aqi:.1f}</h1>
            <p style="color: white; margin: 0; font-size: 18px;"><b>{category_name}</b></p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.metric("Category", category_name)
        st.metric("Confidence", f"{confidence*100:.1f}%" if confidence else "N/A")
        
        # Alert if AQI > 300
        if aqi > 300:
            alert_level = HealthPrecautionsEngine.get_alert_level(aqi)
            if alert_level == "CRITICAL":
                st.markdown(f"""
                <div class="alert-critical">
                    <b>CRITICAL ALERT</b><br>
                    AQI {aqi:.1f} exceeds safe limits. Take immediate precautions.
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class="alert-high">
                    <b>HIGH ALERT</b><br>
                    AQI {aqi:.1f} is unhealthy. Limit outdoor activities.
                </div>
                """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="alert-good">
                <b>NORMAL CONDITIONS</b><br>
                AQI {aqi:.1f} is within acceptable range. Outdoor activities are safe.
            </div>
            """, unsafe_allow_html=True)
    
    with col3:
        # AQI Gauge Chart
        fig = create_aqi_gauge(aqi)
        st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    # ============== HEALTH PRECAUTIONS ==============
    st.markdown("## 🏥 Health Precautions & Recommendations")
    
    precautions = HealthPrecautionsEngine.get_precautions(category_id)
    tips = QuickHealthTips.get_tips(category_id)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown(f"### {precautions['level']} Air Quality")
        st.markdown(f"**{precautions['main_message']}**")
        
        if precautions['precautions']:
            st.markdown("**Recommended Actions:**")
            for precaution in precautions['precautions']:
                st.markdown(f"• {precaution}")
        
        st.markdown(f"\n{precautions['general_info']}")
    
    with col2:
        st.markdown("**Quick Tips:**")
        for tip in tips:
            st.markdown(f"• {tip}")
    
    st.markdown("---")
    
    # ============== POLLUTANT ANALYSIS ==============
    st.markdown("## 🔬 Pollutant Analysis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Pollutant values chart
        pollutants_list = list(input_data.keys())
        values_list = list(input_data.values())
        
        fig = go.Figure(data=[
            go.Bar(
                x=pollutants_list,
                y=values_list,
                marker=dict(color='#1f77b4'),
                text=[f'{v:.1f}' for v in values_list],
                textposition='auto'
            )
        ])
        
        fig.update_layout(
            title="Pollutant Levels",
            xaxis_title="Pollutant",
            yaxis_title="Concentration",
            hovermode='x',
            template='plotly_white'
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Health effects of unsafe pollutants
        unsafe = PollutantHealthEffects.get_unsafe_pollutants(input_data)
        
        if unsafe:
            st.warning("⚠️ **Pollutants Exceeding Safe Levels:**")
            for pollutant in unsafe:
                info = PollutantHealthEffects.get_pollutant_info(pollutant)
                with st.expander(f"{pollutant} ({info.get('name', 'Unknown')})"):
                    st.markdown("**Health Effects:**")
                    for effect in info.get('health_effects', []):
                        st.markdown(f"• {effect}")
        else:
            st.success("✅ **All pollutants are within safe levels!**")
    
    st.markdown("---")
    
    # ============== COMPARISON & INSIGHTS ==============
    st.markdown("## 💡 Insights & Comparison")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### AQI Scale")
        scale_data = {
            'Range': ['0-50', '51-100', '101-200', '201-300', '301-400', '401+'],
            'Category': ['Good', 'Satisfactory', 'Moderate', 'Poor', 'Very Poor', 'Severe'],
            'Status': ['✅', '✅', '⚠️', '❌', '🚨', '🆘']
        }
        st.table(pd.DataFrame(scale_data))
    
    with col2:
        st.markdown("### Prediction Confidence")
        if confidence:
            confidence_level = "High" if confidence > 0.8 else ("Medium" if confidence > 0.6 else "Low")
            st.markdown(f"**Confidence Level**: {confidence_level} ({confidence*100:.1f}%)")
            st.progress(float(confidence))
        st.markdown(f"\n**Input Data Quality**: {'Good ✅' if len(input_data) == 6 else 'Incomplete ⚠️'}")


def create_aqi_gauge(aqi_value):
    """Create a gauge chart for AQI"""
    
    fig = go.Figure(go.Indicator(
        mode="gauge+number+delta",
        value=aqi_value,
        domain={'x': [0, 1], 'y': [0, 1]},
        title={'text': "AQI Gauge"},
        delta={'reference': 100},
        gauge={
            'axis': {'range': [0, 500]},
            'bar': {'color': "darkblue"},
            'steps': [
                {'range': [0, 50], 'color': "#00E400"},
                {'range': [50, 100], 'color': "#FFFF00"},
                {'range': [100, 200], 'color': "#FF7E00"},
                {'range': [200, 300], 'color': "#FF0000"},
                {'range': [300, 400], 'color': "#8B0000"},
                {'range': [400, 500], 'color': "#4B0000"}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': 300
            }
        }
    ))
    
    fig.update_layout(height=300)
    return fig


if __name__ == "__main__":
    main()
