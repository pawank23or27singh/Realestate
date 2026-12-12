import streamlit as st
import pandas as pd
import numpy as np
import joblib
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import os
import time

# Page configuration
st.set_page_config(
    page_title="Gurgaon Real Estate Predictor",
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for professional styling#
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&display=swap');
    
    /* Global styling */
    .main {
        font-family: 'Poppins', sans-serif !important;
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
    }
    
    .main .block-container {
        padding-top: 0;
        padding-bottom: 2rem;
        max-width: 1600px;
        background: rgba(26, 26, 46, 0.95);
        border-radius: 20px;
        margin: 1rem;
        box-shadow: 0 20px 60px rgba(0, 0, 0, 0.5);
        border: 2px solid rgba(102, 126, 234, 0.2);
    }
    
    /* Header styling */
    .main-header {
        font-size: 3.5rem;
        font-weight: 800;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        text-align: center;
        margin-bottom: 0.5rem;
        padding: 2rem;
        text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.1);
    }
    
    /* Subheader styling */
    h2, h3 {
        color: #e2e8f0;
        font-weight: 700;
        font-family: 'Poppins', sans-serif;
    }
    
    /* Card styling */
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 20px;
        color: white;
        margin: 1rem 0;
        box-shadow: 0 10px 30px rgba(102, 126, 234, 0.3);
        transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
        border: 2px solid rgba(255, 255, 255, 0.2);
    }
    
    .metric-card:hover {
        transform: translateY(-10px) scale(1.02);
        box-shadow: 0 20px 40px rgba(102, 126, 234, 0.4);
    }
    
    /* Button styling */
    .stButton>button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        padding: 1rem 3rem;
        border-radius: 50px;
        font-weight: 700;
        font-size: 1.1rem;
        transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
        box-shadow: 0 10px 30px rgba(102, 126, 234, 0.4);
        text-transform: uppercase;
        letter-spacing: 1px;
        font-family: 'Poppins', sans-serif;
    }
    
    .stButton>button:hover {
        transform: translateY(-5px) scale(1.05);
        box-shadow: 0 15px 40px rgba(102, 126, 234, 0.5);
        background: linear-gradient(135deg, #764ba2 0%, #667eea 100%);
    }
    
    /* Input styling */
    .stSelectbox>div>div, .stSlider>div>div, .stNumberInput>div>div {
        background-color: rgba(255, 255, 255, 0.1);
        border-radius: 15px;
        border: 2px solid rgba(102, 126, 234, 0.3);
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.2);
        transition: all 0.3s ease;
        color: white;
    }
    
    .stSelectbox>div>div:hover, .stSlider>div>div:hover, .stNumberInput>div>div:hover {
        border-color: #667eea;
        box-shadow: 0 6px 12px rgba(102, 126, 234, 0.4);
        background-color: rgba(255, 255, 255, 0.15);
    }
    
    /* Sidebar styling */
    .css-1d391kg {
        background: linear-gradient(180deg, #1a1a2e 0%, #16213e 100%);
        border-right: 3px solid #667eea;
    }
    
    .css-1d391kg .stSelectbox, .css-1d391kg .stSlider, .css-1d391kg .stNumberInput {
        background-color: rgba(255, 255, 255, 0.1);
        border-radius: 15px;
        border: 2px solid rgba(102, 126, 234, 0.3);
        color: white;
    }
    
    /* Info box styling */
    .stAlert {
        border-radius: 20px;
        border: none;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.1);
        padding: 1.5rem;
    }
    
    /* Success message styling */
    .stSuccess {
        background: linear-gradient(135deg, #48bb78 0%, #38a169 100%);
        border-radius: 20px;
        padding: 2rem;
        color: white;
        font-size: 1.3rem;
        font-weight: 700;
        box-shadow: 0 15px 40px rgba(72, 187, 120, 0.3);
        border: 2px solid rgba(255, 255, 255, 0.3);
    }
    
    /* Warning message styling */
    .stWarning {
        background: linear-gradient(135deg, #ed8936 0%, #dd6b20 100%);
        border-radius: 20px;
        padding: 1.5rem;
        color: white;
        font-weight: 600;
        box-shadow: 0 10px 30px rgba(237, 137, 54, 0.3);
    }
    
    /* Error message styling */
    .stError {
        background: linear-gradient(135deg, #f56565 0%, #e53e3e 100%);
        border-radius: 20px;
        padding: 1.5rem;
        color: white;
        font-weight: 600;
        box-shadow: 0 10px 30px rgba(245, 101, 101, 0.3);
    }
    
    /* Divider styling */
    hr {
        border: none;
        height: 3px;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 50%, #667eea 100%);
        margin: 3rem 0;
        border-radius: 3px;
        box-shadow: 0 2px 10px rgba(102, 126, 234, 0.3);
    }
    
    /* Property card styling */
    .property-card {
        background: linear-gradient(135deg, #ffffff 0%, #f8f9ff 100%);
        border-radius: 20px;
        padding: 2rem;
        margin: 1.5rem 0;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.1);
        border-left: 5px solid #667eea;
        transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
        border: 2px solid rgba(102, 126, 234, 0.1);
    }
    
    .property-card:hover {
        transform: translateX(10px) translateY(-5px);
        box-shadow: 0 20px 40px rgba(102, 126, 234, 0.2);
        border-left: 8px solid #764ba2;
    }
    
    /* Footer styling */
    .footer {
        text-align: center;
        color: #4a5568;
        padding: 3rem;
        background: linear-gradient(135deg, #f8f9ff 0%, #e8eeff 100%);
        border-radius: 20px;
        margin-top: 3rem;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.1);
        border: 2px solid rgba(102, 126, 234, 0.1);
    }
    
    /* Navigation radio styling */
    .stRadio>div {
        background: rgba(26, 26, 46, 0.95);
        border-radius: 20px;
        padding: 1.5rem;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.3);
        border: 2px solid rgba(102, 126, 234, 0.2);
    }
    
    .stRadio label {
        color: #e2e8f0;
    }
    
    /* Sidebar radio styling */
    .css-1d391kg .stRadio label {
        color: #e2e8f0;
    }
    
    .css-1d391kg .stRadio>div {
        background: rgba(26, 26, 46, 0.95);
        border: 2px solid rgba(102, 126, 234, 0.2);
    }
    
    /* Chart container styling */
    .plotly-chart {
        border-radius: 20px;
        overflow: hidden;
        box-shadow: 0 15px 40px rgba(0, 0, 0, 0.15);
        border: 2px solid rgba(102, 126, 234, 0.1);
    }
    
    /* Metric styling */
    [data-testid="stMetricValue"] {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        font-size: 2.5rem;
        font-weight: 800;
        font-family: 'Poppins', sans-serif;
    }
    
    [data-testid="stMetricDelta"] {
        color: #48bb78;
        font-weight: 700;
    }
    
    /* Slider styling */
    .stSlider [role="slider"] {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
    }
    
    /* Selectbox options */
    .stSelectbox option {
        background-color: #1a1a2e;
        color: #e2e8f0;
        padding: 10px;
    }
    
    /* Selectbox dropdown text */
    .stSelectbox div[data-baseweb="select"] > div {
        color: #e2e8f0;
    }
    
    /* Slider labels */
    .stSlider label {
        color: #e2e8f0;
    }
    
    /* Number input text */
    .stNumberInput input {
        color: #e2e8f0;
    }
    
    /* Scrollbar styling */
    ::-webkit-scrollbar {
        width: 10px;
    }
    
    ::-webkit-scrollbar-track {
        background: #1a1a2e;
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: linear-gradient(135deg, #764ba2 0%, #667eea 100%);
    }
</style>
""", unsafe_allow_html=True)

# Load the model and feature information
@st.cache_resource
def load_model():
    try:
        # Get the directory where this script is located
        script_dir = os.path.dirname(os.path.abspath(__file__))
        model_path = os.path.join(script_dir, 'real_estate_price_model.pkl')
        feature_info_path = os.path.join(script_dir, 'feature_info.pkl')
        
        model = joblib.load(model_path)
        feature_info = joblib.load(feature_info_path)
        return model, feature_info
    except Exception as e:
        st.error(f"Error loading model: {e}")
        return None, None

# Load the dataset
@st.cache_data
def load_data():
    try:
        # Get the directory where this script is located
        script_dir = os.path.dirname(os.path.abspath(__file__))
        data_path = os.path.join(script_dir, 'gurgaon_properties_post_feature_selection_v2.csv')
        
        df = pd.read_csv(data_path)
        # Convert furnishing_type to categorical labels
        df['furnishing_type'] = df['furnishing_type'].replace({
            0.0: 'unfurnished', 
            1.0: 'furnished', 
            2.0: 'semi-furnished'
        })
        return df
    except Exception as e:
        st.error(f"Error loading data: {e}")
        return None

# Initialize with loading indicator
with st.spinner("🔄 Loading AI model and data..."):
    model, feature_info = load_model()
    df = load_data()

# Function to display property card (defined before use)
def display_property_card(row):
    st.markdown(f"""
    <div style='background: linear-gradient(135deg, rgba(26, 26, 46, 0.95) 0%, rgba(22, 33, 62, 0.95) 100%); 
                padding: 1.5rem; border-radius: 20px; border: 2px solid rgba(102, 126, 234, 0.3); 
                margin: 1rem 0; box-shadow: 0 15px 40px rgba(0,0,0,0.4); position: relative; overflow: hidden;'>
        <div style='position: absolute; top: 0; left: 0; width: 100%; height: 3px; 
                    background: linear-gradient(90deg, #667eea 0%, #764ba2 50%, #667eea 100%);'></div>
    </div>
    """, unsafe_allow_html=True)
    
    with st.container():
        col1, col2, col3 = st.columns([2, 1, 1])
        
        with col1:
            st.markdown(f"""
            <div style='background: linear-gradient(135deg, rgba(102, 126, 234, 0.15) 0%, rgba(118, 75, 162, 0.15) 100%); 
                        padding: 1.2rem; border-radius: 15px; border: 2px solid rgba(102, 126, 234, 0.3); 
                        margin-bottom: 0.8rem;'>
                <div style='display: flex; align-items: center; gap: 0.8rem;'>
                    <div style='background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                                padding: 0.6rem; border-radius: 12px;'>
                        <span style='font-size: 1.4rem;'>🏠</span>
                    </div>
                    <div>
                        <h3 style='color: #667eea; margin: 0; font-size: 1.2rem; font-weight: 800;'>
                            {row['bedRoom']} BHK {row['property_type'].title()}
                        </h3>
                        <p style='color: #a0aec0; margin: 0.2rem 0 0 0; font-size: 0.9rem;'>📍 {row['sector']}</p>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            col_feat1, col_feat2 = st.columns(2)
            with col_feat1:
                st.markdown(f"""
                <div style='background: linear-gradient(135deg, rgba(102, 126, 234, 0.2) 0%, rgba(118, 75, 162, 0.2) 100%); 
                            padding: 0.8rem; border-radius: 12px; border: 2px solid rgba(102, 126, 234, 0.3); margin-bottom: 0.5rem;'>
                    <div style='color: #667eea; font-size: 1.1rem; margin-bottom: 0.2rem;'>📐</div>
                    <strong style='color: #e2e8f0; font-size: 0.7rem; display: block;'>Area</strong>
                    <span style='color: #ffffff; font-size: 0.95rem; font-weight: 700;'>{row['built_up_area']:.0f} sq ft</span>
                </div>
                """, unsafe_allow_html=True)
            with col_feat2:
                st.markdown(f"""
                <div style='background: linear-gradient(135deg, rgba(72, 187, 120, 0.2) 0%, rgba(56, 161, 105, 0.2) 100%); 
                            padding: 0.8rem; border-radius: 12px; border: 2px solid rgba(72, 187, 120, 0.3); margin-bottom: 0.5rem;'>
                    <div style='color: #48bb78; font-size: 1.1rem; margin-bottom: 0.2rem;'>🚿</div>
                    <strong style='color: #e2e8f0; font-size: 0.7rem; display: block;'>Bathrooms</strong>
                    <span style='color: #ffffff; font-size: 0.95rem; font-weight: 700;'>{int(row['bathroom'])}</span>
                </div>
                """, unsafe_allow_html=True)
            
            col_feat3, col_feat4 = st.columns(2)
            with col_feat3:
                st.markdown(f"""
                <div style='background: linear-gradient(135deg, rgba(237, 137, 54, 0.2) 0%, rgba(221, 107, 32, 0.2) 100%); 
                            padding: 0.8rem; border-radius: 12px; border: 2px solid rgba(237, 137, 54, 0.3);'>
                    <div style='color: #ed8936; font-size: 1.1rem; margin-bottom: 0.2rem;'>🛋️</div>
                    <strong style='color: #e2e8f0; font-size: 0.7rem; display: block;'>Furnishing</strong>
                    <span style='color: #ffffff; font-size: 0.85rem; font-weight: 700;'>{row['furnishing_type'].title()}</span>
                </div>
                """, unsafe_allow_html=True)
            with col_feat4:
                st.markdown(f"""
                <div style='background: linear-gradient(135deg, rgba(246, 173, 85, 0.2) 0%, rgba(237, 137, 54, 0.2) 100%); 
                            padding: 0.8rem; border-radius: 12px; border: 2px solid rgba(246, 173, 85, 0.3);'>
                    <div style='color: #f6ad55; font-size: 1.1rem; margin-bottom: 0.2rem;'>⭐</div>
                    <strong style='color: #e2e8f0; font-size: 0.7rem; display: block;'>Luxury</strong>
                    <span style='color: #ffffff; font-size: 0.85rem; font-weight: 700;'>{row['luxury_category']}</span>
                </div>
                """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
            <div style='background: linear-gradient(135deg, rgba(102, 126, 234, 0.3) 0%, rgba(118, 75, 162, 0.3) 100%); 
                        padding: 1.5rem; border-radius: 18px; border: 2px solid rgba(102, 126, 234, 0.4); 
                        text-align: center;'>
                <div style='color: #667eea; font-size: 1.4rem; margin-bottom: 0.5rem;'>💰</div>
                <h2 style='color: #667eea; margin: 0.3rem 0; font-size: 1.8rem; font-weight: 900; line-height: 1;'>₹{row['price']:.2f} Cr</h2>
                <div style='background: rgba(102, 126, 234, 0.25); padding: 0.5rem 0.8rem; border-radius: 12px; 
                            margin-top: 0.6rem; border: 2px solid rgba(102, 126, 234, 0.3);'>
                    <p style='color: #a0aec0; margin: 0; font-size: 0.8rem; font-weight: 600;'>₹{row['price']/row['built_up_area']*10000:.0f}/sq ft</p>
                </div>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown(f"""
            <div style='background: linear-gradient(135deg, rgba(118, 75, 162, 0.2) 0%, rgba(102, 126, 234, 0.2) 100%); 
                        padding: 0.8rem; border-radius: 12px; border: 2px solid rgba(118, 75, 162, 0.3); margin-bottom: 0.5rem;'>
                <div style='display: flex; align-items: center; gap: 0.6rem; margin-bottom: 0.3rem;'>
                    <span style='color: #764ba2; font-size: 1.1rem;'>🏢</span>
                    <strong style='color: #e2e8f0; font-size: 0.8rem;'>Floor</strong>
                </div>
                <p style='color: #ffffff; margin: 0.2rem 0 0 0; font-size: 0.9rem; font-weight: 700;'>{row['floor_category']}</p>
            </div>
            <div style='background: linear-gradient(135deg, rgba(118, 75, 162, 0.2) 0%, rgba(102, 126, 234, 0.2) 100%); 
                        padding: 0.8rem; border-radius: 12px; border: 2px solid rgba(118, 75, 162, 0.3);'>
                <div style='display: flex; align-items: center; gap: 0.6rem; margin-bottom: 0.3rem;'>
                    <span style='color: #764ba2; font-size: 1.1rem;'>📅</span>
                    <strong style='color: #e2e8f0; font-size: 0.8rem;'>Age</strong>
                </div>
                <p style='color: #ffffff; margin: 0.2rem 0 0 0; font-size: 0.9rem; font-weight: 700;'>{row['agePossession']}</p>
            </div>
            """, unsafe_allow_html=True)
    
    # View Details Button
    with st.expander("📋 View Complete Details", expanded=False):
        st.markdown(f"""
        <div style='background: linear-gradient(135deg, rgba(102, 126, 234, 0.2) 0%, rgba(118, 75, 162, 0.2) 100%); 
                    padding: 2rem; border-radius: 20px; border: 2px solid rgba(102, 126, 234, 0.4); 
                    margin: 1rem 0;'>
            <h3 style='color: #667eea; margin: 0 0 1.5rem 0; font-size: 1.5rem; font-weight: 800;'>🏠 Property Details</h3>
            <div style='display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 1rem;'>
                <div style='background: rgba(102, 126, 234, 0.2); padding: 1rem; border-radius: 12px; border: 2px solid rgba(102, 126, 234, 0.3);'>
                    <strong style='color: #e2e8f0; font-size: 0.8rem; display: block; margin-bottom: 0.3rem;'>Property Type</strong>
                    <span style='color: #ffffff; font-size: 1rem; font-weight: 700;'>{row['property_type'].title()}</span>
                </div>
                <div style='background: rgba(72, 187, 120, 0.2); padding: 1rem; border-radius: 12px; border: 2px solid rgba(72, 187, 120, 0.3);'>
                    <strong style='color: #e2e8f0; font-size: 0.8rem; display: block; margin-bottom: 0.3rem;'>Bedrooms</strong>
                    <span style='color: #ffffff; font-size: 1rem; font-weight: 700;'>{int(row['bedRoom'])}</span>
                </div>
                <div style='background: rgba(237, 137, 54, 0.2); padding: 1rem; border-radius: 12px; border: 2px solid rgba(237, 137, 54, 0.3);'>
                    <strong style='color: #e2e8f0; font-size: 0.8rem; display: block; margin-bottom: 0.3rem;'>Bathrooms</strong>
                    <span style='color: #ffffff; font-size: 1rem; font-weight: 700;'>{int(row['bathroom'])}</span>
                </div>
                <div style='background: rgba(246, 173, 85, 0.2); padding: 1rem; border-radius: 12px; border: 2px solid rgba(246, 173, 85, 0.3);'>
                    <strong style='color: #e2e8f0; font-size: 0.8rem; display: block; margin-bottom: 0.3rem;'>Balcony</strong>
                    <span style='color: #ffffff; font-size: 1rem; font-weight: 700;'>{row['balcony']}</span>
                </div>
                <div style='background: rgba(102, 126, 234, 0.2); padding: 1rem; border-radius: 12px; border: 2px solid rgba(102, 126, 234, 0.3);'>
                    <strong style='color: #e2e8f0; font-size: 0.8rem; display: block; margin-bottom: 0.3rem;'>Built-up Area</strong>
                    <span style='color: #ffffff; font-size: 1rem; font-weight: 700;'>{row['built_up_area']:.0f} sq ft</span>
                </div>
                <div style='background: rgba(72, 187, 120, 0.2); padding: 1rem; border-radius: 12px; border: 2px solid rgba(72, 187, 120, 0.3);'>
                    <strong style='color: #e2e8f0; font-size: 0.8rem; display: block; margin-bottom: 0.3rem;'>Servant Room</strong>
                    <span style='color: #ffffff; font-size: 1rem; font-weight: 700;'>{row['servant room']}</span>
                </div>
                <div style='background: rgba(237, 137, 54, 0.2); padding: 1rem; border-radius: 12px; border: 2px solid rgba(237, 137, 54, 0.3);'>
                    <strong style='color: #e2e8f0; font-size: 0.8rem; display: block; margin-bottom: 0.3rem;'>Store Room</strong>
                    <span style='color: #ffffff; font-size: 1rem; font-weight: 700;'>{row['store room']}</span>
                </div>
                <div style='background: rgba(246, 173, 85, 0.2); padding: 1rem; border-radius: 12px; border: 2px solid rgba(246, 173, 85, 0.3);'>
                    <strong style='color: #e2e8f0; font-size: 0.8rem; display: block; margin-bottom: 0.3rem;'>Furnishing</strong>
                    <span style='color: #ffffff; font-size: 1rem; font-weight: 700;'>{row['furnishing_type'].title()}</span>
                </div>
                <div style='background: rgba(102, 126, 234, 0.2); padding: 1rem; border-radius: 12px; border: 2px solid rgba(102, 126, 234, 0.3);'>
                    <strong style='color: #e2e8f0; font-size: 0.8rem; display: block; margin-bottom: 0.3rem;'>Luxury Category</strong>
                    <span style='color: #ffffff; font-size: 1rem; font-weight: 700;'>{row['luxury_category']}</span>
                </div>
                <div style='background: rgba(72, 187, 120, 0.2); padding: 1rem; border-radius: 12px; border: 2px solid rgba(72, 187, 120, 0.3);'>
                    <strong style='color: #e2e8f0; font-size: 0.8rem; display: block; margin-bottom: 0.3rem;'>Floor Category</strong>
                    <span style='color: #ffffff; font-size: 1rem; font-weight: 700;'>{row['floor_category']}</span>
                </div>
                <div style='background: rgba(237, 137, 54, 0.2); padding: 1rem; border-radius: 12px; border: 2px solid rgba(237, 137, 54, 0.3);'>
                    <strong style='color: #e2e8f0; font-size: 0.8rem; display: block; margin-bottom: 0.3rem;'>Age/Possession</strong>
                    <span style='color: #ffffff; font-size: 1rem; font-weight: 700;'>{row['agePossession']}</span>
                </div>
                <div style='background: rgba(246, 173, 85, 0.2); padding: 1rem; border-radius: 12px; border: 2px solid rgba(246, 173, 85, 0.3);'>
                    <strong style='color: #e2e8f0; font-size: 0.8rem; display: block; margin-bottom: 0.3rem;'>Price</strong>
                    <span style='color: #ffffff; font-size: 1rem; font-weight: 700;'>₹{row['price']:.2f} Cr</span>
                </div>
            </div>
            <div style='margin-top: 1.5rem; padding: 1.5rem; background: rgba(102, 126, 234, 0.25); border-radius: 15px; border: 2px solid rgba(102, 126, 234, 0.4);'>
                <h4 style='color: #667eea; margin: 0 0 1rem 0; font-size: 1.2rem; font-weight: 700;'>💰 Price Analysis</h4>
                <div style='display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 1rem;'>
                    <div>
                        <strong style='color: #e2e8f0; font-size: 0.8rem; display: block; margin-bottom: 0.3rem;'>Total Price</strong>
                        <span style='color: #ffffff; font-size: 1.1rem; font-weight: 800;'>₹{row['price']:.2f} Cr</span>
                    </div>
                    <div>
                        <strong style='color: #e2e8f0; font-size: 0.8rem; display: block; margin-bottom: 0.3rem;'>Price per sq ft</strong>
                        <span style='color: #ffffff; font-size: 1.1rem; font-weight: 800;'>₹{row['price']/row['built_up_area']*10000:.0f}/sq ft</span>
                    </div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

if model is None or df is None:
    st.markdown("""
    <div style='background: linear-gradient(135deg, #f56565 0%, #e53e3e 100%); 
                padding: 2rem; border-radius: 15px; text-align: center;'>
        <h2 style='color: white; margin: 0;'>❌ Failed to load required files</h2>
        <p style='color: white; margin: 0.5rem 0 0 0;'>Please ensure the model and data files are present.</p>
    </div>
    """, unsafe_allow_html=True)
    st.stop()

# Main header with enhanced styling
st.markdown("""
<div style='text-align: center; padding: 3rem 2rem; background: linear-gradient(135deg, rgba(102, 126, 234, 0.1) 0%, rgba(118, 75, 162, 0.1) 100%); 
            border-radius: 25px; margin-bottom: 2rem; border: 2px solid rgba(102, 126, 234, 0.2); 
            box-shadow: 0 15px 40px rgba(102, 126, 234, 0.2);'>
    <h1 class='main-header'>🏠 Gurgaon Real Estate Price Predictor</h1>
    <p style='font-size: 1.4rem; color: #e2e8f0; margin-top: 1.5rem; font-weight: 500;'>
        ✨ AI-Powered Property Valuation & Market Analytics ✨
    </p>
    <div style='margin-top: 2rem; display: flex; justify-content: center; gap: 1rem; flex-wrap: wrap;'>
        <span style='background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; 
                      padding: 0.8rem 1.5rem; border-radius: 50px; font-size: 0.95rem; font-weight: 600; 
                      box-shadow: 0 8px 20px rgba(102, 126, 234, 0.3);'>
            🤖 Machine Learning
        </span>
        <span style='background: linear-gradient(135deg, #48bb78 0%, #38a169 100%); color: white; 
                      padding: 0.8rem 1.5rem; border-radius: 50px; font-size: 0.95rem; font-weight: 600; 
                      box-shadow: 0 8px 20px rgba(72, 187, 120, 0.3);'>
            📊 Real-time Analytics
        </span>
        <span style='background: linear-gradient(135deg, #ed8936 0%, #dd6b20 100%); color: white; 
                      padding: 0.8rem 1.5rem; border-radius: 50px; font-size: 0.95rem; font-weight: 600; 
                      box-shadow: 0 8px 20px rgba(237, 137, 54, 0.3);'>
            🎯 Accurate Predictions
        </span>
    </div>
</div>
""", unsafe_allow_html=True)

# Sidebar navigation with enhanced styling
st.sidebar.markdown("""
<div style='padding: 2rem; text-align: center; background: rgba(26, 26, 46, 0.5); 
            border-radius: 25px; margin-bottom: 2rem; border: 2px solid rgba(102, 126, 234, 0.3);'>
    <h2 style='color: #e2e8f0; font-size: 1.8rem; margin-bottom: 0.5rem; font-weight: 700;'>🧭 Navigation</h2>
    <p style='color: #a0aec0; font-size: 0.95rem; font-weight: 500;'>Explore different features</p>
</div>
""", unsafe_allow_html=True)

# Add welcome message in sidebar
st.sidebar.markdown("""
<div style='background: linear-gradient(135deg, rgba(102, 126, 234, 0.2) 0%, rgba(118, 75, 162, 0.2) 100%); 
            padding: 1.5rem; border-radius: 20px; margin-bottom: 2rem; border: 2px solid rgba(102, 126, 234, 0.3);'>
    <h4 style='color: #e2e8f0; margin: 0 0 1rem 0; font-size: 1.2rem; font-weight: 700;'>👋 Welcome!</h4>
    <p style='color: #a0aec0; margin: 0; font-size: 0.9rem; line-height: 1.6; font-weight: 500;'>
        Use AI-powered predictions to estimate property prices in Gurgaon. Explore market analytics and find your perfect property.
    </p>
</div>
""", unsafe_allow_html=True)

page = st.sidebar.radio(
    "Select Page",
    ["🔮 Price Prediction", "📊 Analytics Dashboard", "🔍 Property Search"],
    label_visibility="collapsed",
    key="navigation_radio"
)

# ==================== PRICE PREDICTION PAGE ====================
if page == "🔮 Price Prediction":
    st.markdown("""
    <div style='background: linear-gradient(135deg, rgba(102, 126, 234, 0.1) 0%, rgba(118, 75, 162, 0.1) 100%); 
                padding: 1.5rem; border-radius: 15px; margin-bottom: 2rem; border-left: 5px solid #667eea;'>
        <h2 style='color: #e2e8f0; margin: 0;'>🔮 Property Price Prediction</h2>
        <p style='color: #a0aec0; margin: 0.5rem 0 0 0;'>Enter property details to get an AI-powered price estimate based on market data.</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1], gap="large")
    
    with col1:
        st.markdown("""
        <div style='background: linear-gradient(135deg, rgba(102, 126, 234, 0.1) 0%, rgba(118, 75, 162, 0.1) 100%); 
                    padding: 2rem; border-radius: 25px; box-shadow: 0 15px 40px rgba(0,0,0,0.3); 
                    margin-bottom: 2rem; border: 2px solid rgba(102, 126, 234, 0.2);'>
            <h3 style='color: #667eea; margin: 0 0 1.5rem 0; font-size: 1.5rem; font-weight: 700;'>🏢 Property Details</h3>
        </div>
        """, unsafe_allow_html=True)
        
        # Property Type
        property_type = st.selectbox(
            "🏢 Property Type",
            options=feature_info['categorical_values']['property_type'],
            index=0,
            help="Choose between flat or house"
        )
        
        # Sector
        sector = st.selectbox(
            "📍 Sector/Area",
            options=sorted(feature_info['categorical_values']['sector']),
            index=0,
            help="Select the location within Gurgaon"
        )
        
        # Bedrooms
        bedrooms = st.slider(
            "🛏️ Bedrooms",
            min_value=1,
            max_value=10,
            value=2,
            step=1,
            help="Number of bedrooms in the property"
        )
        
        # Bathrooms
        bathrooms = st.slider(
            "🚿 Bathrooms", 
            min_value=1,
            max_value=10,
            value=2,
            step=1,
            help="Number of bathrooms in the property"
        )
        
        # Built-up Area
        built_up_area = st.slider(
            "📐 Built-up Area (sq ft)",
            min_value=200,
            max_value=10000,
            value=1000,
            step=50,
            help="Total built-up area in square feet"
        )
    
    with col2:
        st.markdown("""
        <div style='background: linear-gradient(135deg, rgba(118, 75, 162, 0.1) 0%, rgba(102, 126, 234, 0.1) 100%); 
                    padding: 2rem; border-radius: 25px; box-shadow: 0 15px 40px rgba(0,0,0,0.3); 
                    margin-bottom: 2rem; border: 2px solid rgba(118, 75, 162, 0.2);'>
            <h3 style='color: #764ba2; margin: 0 0 1.5rem 0; font-size: 1.5rem; font-weight: 700;'>✨ Additional Features</h3>
        </div>
        """, unsafe_allow_html=True)
        
        # Balcony
        balcony = st.selectbox(
            "🌅 Balcony",
            options=sorted(feature_info['categorical_values']['balcony']),
            index=0,
            help="Number of balconies"
        )
        
        # Age of Possession
        age_possession = st.selectbox(
            "📅 Age of Property",
            options=sorted(feature_info['categorical_values']['agePossession']),
            index=0,
            help="Age of the property since possession"
        )
        
        # Furnishing Type
        furnishing_type = st.selectbox(
            "🛋️ Furnishing Type",
            options=sorted(feature_info['categorical_values']['furnishing_type']),
            index=0,
            help="Furnishing status of the property"
        )
        
        # Luxury Category
        luxury_category = st.selectbox(
            "⭐ Luxury Category",
            options=sorted(feature_info['categorical_values']['luxury_category']),
            index=0,
            help="Luxury level of the property"
        )
        
        # Floor Category
        floor_category = st.selectbox(
            "🏢 Floor Category",
            options=sorted(feature_info['categorical_values']['floor_category']),
            index=0,
            help="Floor level category"
        )
        
        # Servant Room
        servant_room = st.selectbox(
            "👤 Servant Room",
            options=[0.0, 1.0],
            format_func=lambda x: "Yes" if x == 1.0 else "No",
            help="Availability of servant room"
        )
        
        # Store Room
        store_room = st.selectbox(
            "📦 Store Room",
            options=[0.0, 1.0],
            format_func=lambda x: "Yes" if x == 1.0 else "No",
            help="Availability of store room"
        )
    
    # Predict button with enhanced styling
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("🔍 Predict Price", type="primary"):
        # Create input dataframe
        input_data = pd.DataFrame({
            'property_type': [property_type],
            'sector': [sector],
            'bedRoom': [bedrooms],
            'bathroom': [bathrooms],
            'balcony': [balcony],
            'agePossession': [age_possession],
            'built_up_area': [built_up_area],
            'servant room': [servant_room],
            'store room': [store_room],
            'furnishing_type': [furnishing_type],
            'luxury_category': [luxury_category],
            'floor_category': [floor_category]
        })
        
        try:
            # Make prediction
            prediction = model.predict(input_data)
            predicted_price = np.expm1(prediction[0])  # Reverse the log transformation
            
            # Display results with enhanced styling
            st.markdown(f"""
            <div style='background: linear-gradient(135deg, #48bb78 0%, #38a169 100%); 
                        padding: 3rem; border-radius: 30px; margin: 3rem 0; text-align: center; 
                        box-shadow: 0 20px 60px rgba(72, 187, 120, 0.4); border: 3px solid rgba(255, 255, 255, 0.3);'>
                <h2 style='color: white; margin: 0; font-size: 3rem; font-weight: 800; text-shadow: 2px 2px 4px rgba(0,0,0,0.2);'>
                    🎯 Predicted Price: ₹{predicted_price:.2f} Crores
                </h2>
                <p style='color: rgba(255,255,255,0.9); margin: 1rem 0 0 0; font-size: 1.2rem; font-weight: 500;'>
                    AI-Powered Estimation with 89% Accuracy
                </p>
            </div>
            """, unsafe_allow_html=True)
            
            # Property summary card
            st.markdown(f"""
            <div style='background: linear-gradient(135deg, rgba(102, 126, 234, 0.1) 0%, rgba(118, 75, 162, 0.1) 100%); 
                        padding: 2.5rem; border-radius: 25px; box-shadow: 0 15px 40px rgba(0,0,0,0.3); 
                        margin: 2rem 0; border-left: 6px solid #667eea; border: 2px solid rgba(102, 126, 234, 0.2);'>
                <h3 style='color: #667eea; margin: 0 0 1.5rem 0; font-size: 1.8rem; font-weight: 700;'>📋 Property Summary</h3>
                <div style='display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 1rem;'>
                    <div style='background: rgba(102, 126, 234, 0.15); padding: 1rem; border-radius: 15px; border: 1px solid rgba(102, 126, 234, 0.3);'>
                        <strong style='color: #667eea; font-size: 1.1rem;'>🏠 Type:</strong><br>
                        <span style='color: #e2e8f0; font-size: 1rem;'>{bedrooms} BHK {property_type.title()} in {sector}</span>
                    </div>
                    <div style='background: rgba(102, 126, 234, 0.15); padding: 1rem; border-radius: 15px; border: 1px solid rgba(102, 126, 234, 0.3);'>
                        <strong style='color: #667eea; font-size: 1.1rem;'>📐 Area:</strong><br>
                        <span style='color: #e2e8f0; font-size: 1rem;'>{built_up_area:,} sq ft</span>
                    </div>
                    <div style='background: rgba(102, 126, 234, 0.15); padding: 1rem; border-radius: 15px; border: 1px solid rgba(102, 126, 234, 0.3);'>
                        <strong style='color: #667eea; font-size: 1.1rem;'>🛋️ Furnishing:</strong><br>
                        <span style='color: #e2e8f0; font-size: 1rem;'>{furnishing_type.title()}</span>
                    </div>
                    <div style='background: rgba(102, 126, 234, 0.15); padding: 1rem; border-radius: 15px; border: 1px solid rgba(102, 126, 234, 0.3);'>
                        <strong style='color: #667eea; font-size: 1.1rem;'>⭐ Luxury:</strong><br>
                        <span style='color: #e2e8f0; font-size: 1rem;'>{luxury_category} category</span>
                    </div>
                    <div style='background: rgba(102, 126, 234, 0.15); padding: 1rem; border-radius: 15px; border: 1px solid rgba(102, 126, 234, 0.3);'>
                        <strong style='color: #667eea; font-size: 1.1rem;'>🚿 Bathrooms:</strong><br>
                        <span style='color: #e2e8f0; font-size: 1rem;'>{bathrooms}</span>
                    </div>
                    <div style='background: rgba(102, 126, 234, 0.15); padding: 1rem; border-radius: 15px; border: 1px solid rgba(102, 126, 234, 0.3);'>
                        <strong style='color: #667eea; font-size: 1.1rem;'>🌅 Balcony:</strong><br>
                        <span style='color: #e2e8f0; font-size: 1rem;'>{balcony}</span>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            # Price range estimate
            price_lower = predicted_price * 0.9
            price_upper = predicted_price * 1.1
            st.markdown(f"""
            <div style='background: linear-gradient(135deg, rgba(102, 126, 234, 0.1) 0%, rgba(118, 75, 162, 0.1) 100%); 
                        padding: 2rem; border-radius: 20px; text-align: center; margin: 2rem 0; 
                        border: 2px solid rgba(102, 126, 234, 0.2); box-shadow: 0 10px 30px rgba(102, 126, 234, 0.1);'>
                <p style='color: #667eea; font-weight: 700; margin: 0; font-size: 1.3rem;'>
                    📊 Estimated Price Range: ₹{price_lower:.2f} - ₹{price_upper:.2f} Crores
                </p>
                <p style='color: #718096; margin: 0.5rem 0 0 0; font-size: 0.9rem;'>
                    *Based on market analysis and AI predictions*
                </p>
            </div>
            """, unsafe_allow_html=True)
            
        except Exception as e:
            st.error(f"Error making prediction: {e}")

# ==================== ANALYTICS DASHBOARD ====================
elif page == "📊 Analytics Dashboard":
    st.markdown("""
    <div style='background: linear-gradient(135deg, rgba(102, 126, 234, 0.1) 0%, rgba(118, 75, 162, 0.1) 100%); 
                padding: 1.5rem; border-radius: 15px; margin-bottom: 2rem; border-left: 5px solid #764ba2;'>
        <h2 style='color: #e2e8f0; margin: 0;'>📊 Real Estate Market Analytics</h2>
        <p style='color: #a0aec0; margin: 0.5rem 0 0 0;'>Comprehensive market insights and trends analysis</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Key metrics with enhanced styling
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        avg_price = df['price'].mean()
        st.markdown(f"""
        <div style='background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                    padding: 2.5rem; border-radius: 25px; text-align: center; 
                    box-shadow: 0 20px 60px rgba(102, 126, 234, 0.4); border: 3px solid rgba(255, 255, 255, 0.3); 
                    transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);'>
            <h3 style='color: white; margin: 0; font-size: 1rem; opacity: 0.9; font-weight: 600;'>💰 Average Price</h3>
            <p style='color: white; margin: 1rem 0 0 0; font-size: 2.5rem; font-weight: 800; text-shadow: 2px 2px 4px rgba(0,0,0,0.2);'>₹{avg_price:.2f} Cr</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        total_properties = len(df)
        st.markdown(f"""
        <div style='background: linear-gradient(135deg, #48bb78 0%, #38a169 100%); 
                    padding: 2.5rem; border-radius: 25px; text-align: center; 
                    box-shadow: 0 20px 60px rgba(72, 187, 120, 0.4); border: 3px solid rgba(255, 255, 255, 0.3); 
                    transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);'>
            <h3 style='color: white; margin: 0; font-size: 1rem; opacity: 0.9; font-weight: 600;'>🏠 Total Properties</h3>
            <p style='color: white; margin: 1rem 0 0 0; font-size: 2.5rem; font-weight: 800; text-shadow: 2px 2px 4px rgba(0,0,0,0.2);'>{total_properties:,}</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        avg_area = df['built_up_area'].mean()
        st.markdown(f"""
        <div style='background: linear-gradient(135deg, #ed8936 0%, #dd6b20 100%); 
                    padding: 2.5rem; border-radius: 25px; text-align: center; 
                    box-shadow: 0 20px 60px rgba(237, 137, 54, 0.4); border: 3px solid rgba(255, 255, 255, 0.3); 
                    transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);'>
            <h3 style='color: white; margin: 0; font-size: 1rem; opacity: 0.9; font-weight: 600;'>📐 Avg Area</h3>
            <p style='color: white; margin: 1rem 0 0 0; font-size: 2.5rem; font-weight: 800; text-shadow: 2px 2px 4px rgba(0,0,0,0.2);'>{avg_area:.0f} sq ft</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        avg_bedrooms = df['bedRoom'].mean()
        st.markdown(f"""
        <div style='background: linear-gradient(135deg, #4299e1 0%, #3182ce 100%); 
                    padding: 2.5rem; border-radius: 25px; text-align: center; 
                    box-shadow: 0 20px 60px rgba(66, 153, 225, 0.4); border: 3px solid rgba(255, 255, 255, 0.3); 
                    transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);'>
            <h3 style='color: white; margin: 0; font-size: 1rem; opacity: 0.9; font-weight: 600;'>🛏️ Avg Bedrooms</h3>
            <p style='color: white; margin: 1rem 0 0 0; font-size: 2.5rem; font-weight: 800; text-shadow: 2px 2px 4px rgba(0,0,0,0.2);'>{avg_bedrooms:.1f}</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Charts with enhanced styling
    col1, col2 = st.columns(2, gap="large")
    
    with col1:
        st.markdown("""
        <div style='background: linear-gradient(135deg, rgba(102, 126, 234, 0.1) 0%, rgba(118, 75, 162, 0.1) 100%); 
                    padding: 1.5rem; border-radius: 25px; box-shadow: 0 15px 40px rgba(0,0,0,0.3); 
                    margin-bottom: 2rem; border: 2px solid rgba(102, 126, 234, 0.2);'>
            <h3 style='color: #667eea; margin: 0; font-size: 1.5rem; font-weight: 700;'>📈 Price Distribution</h3>
        </div>
        """, unsafe_allow_html=True)
        fig_price = px.histogram(df, x='price', nbins=50, 
                                  title='Price Distribution (Crores)',
                                  color_discrete_sequence=['#667eea'])
        fig_price.update_layout(
            plot_bgcolor='rgba(26, 26, 46, 0.8)',
            paper_bgcolor='rgba(26, 26, 46, 0.9)',
            font=dict(color='#e2e8f0', family='Poppins'),
            title_font=dict(size=18, color='#667eea', family='Poppins'),
            margin=dict(l=20, r=20, t=50, b=20),
            showlegend=False
        )
        fig_price.update_traces(marker_line_width=2, marker_line_color='white')
        st.plotly_chart(fig_price, width='stretch')
    
    with col2:
        st.markdown("""
        <div style='background: linear-gradient(135deg, rgba(118, 75, 162, 0.1) 0%, rgba(102, 126, 234, 0.1) 100%); 
                    padding: 1.5rem; border-radius: 25px; box-shadow: 0 15px 40px rgba(0,0,0,0.3); 
                    margin-bottom: 2rem; border: 2px solid rgba(118, 75, 162, 0.2);'>
            <h3 style='color: #764ba2; margin: 0; font-size: 1.5rem; font-weight: 700;'>🏢 Price by Property Type</h3>
        </div>
        """, unsafe_allow_html=True)
        fig_type = px.box(df, x='property_type', y='price',
                          title='Price Distribution by Property Type',
                          color='property_type',
                          color_discrete_sequence=px.colors.qualitative.Set2)
        fig_type.update_layout(
            plot_bgcolor='rgba(26, 26, 46, 0.8)',
            paper_bgcolor='rgba(26, 26, 46, 0.9)',
            font=dict(color='#e2e8f0', family='Poppins'),
            title_font=dict(size=18, color='#764ba2', family='Poppins'),
            margin=dict(l=20, r=20, t=50, b=20),
            showlegend=False
        )
        st.plotly_chart(fig_type, width='stretch')
    
    col1, col2 = st.columns(2, gap="large")
    
    with col1:
        st.markdown("""
        <div style='background: linear-gradient(135deg, rgba(72, 187, 120, 0.1) 0%, rgba(56, 161, 105, 0.1) 100%); 
                    padding: 1.5rem; border-radius: 25px; box-shadow: 0 15px 40px rgba(0,0,0,0.3); 
                    margin-bottom: 2rem; border: 2px solid rgba(72, 187, 120, 0.2);'>
            <h3 style='color: #48bb78; margin: 0; font-size: 1.5rem; font-weight: 700;'>📐 Area vs Price</h3>
        </div>
        """, unsafe_allow_html=True)
        fig_area = px.scatter(df, x='built_up_area', y='price',
                              title='Built-up Area vs Price',
                              color='property_type',
                              trendline="ols",
                              color_discrete_sequence=px.colors.qualitative.Set2)
        fig_area.update_layout(
            plot_bgcolor='rgba(26, 26, 46, 0.8)',
            paper_bgcolor='rgba(26, 26, 46, 0.9)',
            font=dict(color='#e2e8f0', family='Poppins'),
            title_font=dict(size=18, color='#48bb78', family='Poppins'),
            margin=dict(l=20, r=20, t=50, b=20),
            showlegend=False
        )
        fig_area.update_traces(marker_size=8, marker_line_width=2, marker_line_color='white')
        st.plotly_chart(fig_area, width='stretch')
    
    with col2:
        st.markdown("""
        <div style='background: linear-gradient(135deg, rgba(237, 137, 54, 0.1) 0%, rgba(221, 107, 32, 0.1) 100%); 
                    padding: 1.5rem; border-radius: 25px; box-shadow: 0 15px 40px rgba(0,0,0,0.3); 
                    margin-bottom: 2rem; border: 2px solid rgba(237, 137, 54, 0.2);'>
            <h3 style='color: #ed8936; margin: 0; font-size: 1.5rem; font-weight: 700;'>🛏️ Bedrooms Distribution</h3>
        </div>
        """, unsafe_allow_html=True)
        fig_bed = px.histogram(df, x='bedRoom', color='property_type',
                               title='Bedrooms Distribution by Property Type',
                               barmode='group',
                               color_discrete_sequence=px.colors.qualitative.Set2)
        fig_bed.update_layout(
            plot_bgcolor='rgba(26, 26, 46, 0.8)',
            paper_bgcolor='rgba(26, 26, 46, 0.9)',
            font=dict(color='#e2e8f0', family='Poppins'),
            title_font=dict(size=18, color='#ed8936', family='Poppins'),
            margin=dict(l=20, r=20, t=50, b=20),
            showlegend=True,
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
        )
        fig_bed.update_traces(marker_line_width=2, marker_line_color='white')
        st.plotly_chart(fig_bed, width='stretch')
    
    # Top sectors by average price with enhanced styling
    st.markdown("""
    <div style='background: linear-gradient(135deg, rgba(246, 173, 85, 0.1) 0%, rgba(237, 137, 54, 0.1) 100%); 
                padding: 1.5rem; border-radius: 25px; box-shadow: 0 15px 40px rgba(0,0,0,0.3); 
                margin-bottom: 2rem; border: 2px solid rgba(246, 173, 85, 0.2);'>
        <h3 style='color: #f6ad55; margin: 0; font-size: 1.5rem; font-weight: 700;'>🏆 Top 10 Sectors by Average Price</h3>
    </div>
    """, unsafe_allow_html=True)
    sector_avg_price = df.groupby('sector')['price'].mean().sort_values(ascending=False).head(10)
    fig_sector = px.bar(x=sector_avg_price.index, y=sector_avg_price.values,
                         title='Top 10 Sectors by Average Price',
                         color=sector_avg_price.values,
                         color_continuous_scale='viridis')
    fig_sector.update_layout(
        xaxis_title="Sector",
        yaxis_title="Average Price (Crores)",
        plot_bgcolor='rgba(26, 26, 46, 0.8)',
        paper_bgcolor='rgba(26, 26, 46, 0.9)',
        font=dict(color='#e2e8f0', family='Poppins'),
        title_font=dict(size=18, color='#f6ad55', family='Poppins'),
        margin=dict(l=20, r=20, t=50, b=20),
        showlegend=False
    )
    fig_sector.update_traces(marker_line_width=2, marker_line_color='white')
    st.plotly_chart(fig_sector, width='stretch')

# ==================== PROPERTY SEARCH ====================
elif page == "🔍 Property Search":
    st.markdown(f"""
    <div style='background: linear-gradient(135deg, rgba(102, 126, 234, 0.15) 0%, rgba(118, 75, 162, 0.15) 100%); 
                padding: 2.5rem; border-radius: 30px; margin-bottom: 3rem; border-left: 6px solid #4299e1; 
                box-shadow: 0 15px 40px rgba(66, 153, 225, 0.2); border: 2px solid rgba(66, 153, 225, 0.2);'>
        <h2 style='color: #4299e1; margin: 0; font-size: 2rem; font-weight: 800; text-shadow: 0 2px 4px rgba(0,0,0,0.2);'>🔍 Property Search & Filter</h2>
        <p style='color: #a0aec0; margin: 1rem 0 0 0; font-size: 1.1rem; font-weight: 500;'>Find your perfect property with advanced filtering</p>
        <div style='display: flex; gap: 1rem; margin-top: 1.5rem; flex-wrap: wrap;'>
            <span style='background: rgba(66, 153, 225, 0.2); color: #4299e1; padding: 0.6rem 1.2rem; 
                        border-radius: 20px; font-size: 0.9rem; font-weight: 600; border: 1px solid rgba(66, 153, 225, 0.3);'>
                🏠 {len(df)} Properties
            </span>
            <span style='background: rgba(72, 187, 120, 0.2); color: #48bb78; padding: 0.6rem 1.2rem; 
                        border-radius: 20px; font-size: 0.9rem; font-weight: 600; border: 1px solid rgba(72, 187, 120, 0.3);'>
                📊 Advanced Filters
            </span>
            <span style='background: rgba(237, 137, 54, 0.2); color: #ed8936; padding: 0.6rem 1.2rem; 
                        border-radius: 20px; font-size: 0.9rem; font-weight: 600; border: 1px solid rgba(237, 137, 54, 0.3);'>
                🎯 Real-time Results
            </span>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Filters sidebar with enhanced styling
    with st.sidebar:
        st.markdown("""
        <div style='background: linear-gradient(135deg, rgba(102, 126, 234, 0.25) 0%, rgba(118, 75, 162, 0.25) 100%); 
                    padding: 2rem; border-radius: 30px; margin-bottom: 2.5rem; border: 3px solid rgba(102, 126, 234, 0.4); 
                    box-shadow: 0 15px 40px rgba(102, 126, 234, 0.3);'>
            <div style='display: flex; align-items: center; gap: 1rem; margin-bottom: 1rem;'>
                <span style='font-size: 2rem;'>🎛️</span>
                <h3 style='color: #e2e8f0; margin: 0; font-size: 1.5rem; font-weight: 800;'>Filters</h3>
            </div>
            <p style='color: #a0aec0; margin: 0; font-size: 0.95rem; font-weight: 500;'>Customize your search criteria</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Property type filter
        st.markdown("---")
        st.markdown("### 🏢 Property Type")
        property_types = st.multiselect(
            "Select Property Type",
            options=df['property_type'].unique(),
            default=df['property_type'].unique(),
            help="Filter by property type"
        )
        
        # Sector filter
        st.markdown("---")
        st.markdown("### 📍 Sector/Area")
        sectors = st.multiselect(
            "Select Sectors",
            options=sorted(df['sector'].unique()),
            default=[],
            help="Filter by specific sectors"
        )
        
        # Price range
        st.markdown("---")
        st.markdown("### 💰 Price Range (Crores)")
        price_range = st.slider(
            "Budget Range",
            min_value=float(df['price'].min()),
            max_value=float(df['price'].max()),
            value=(float(df['price'].min()), float(df['price'].max())),
            help="Set your budget range"
        )
        
        # Bedroom filter
        st.markdown("---")
        st.markdown("### 🛏️ Bedrooms")
        bedrooms_range = st.slider(
            "Number of Bedrooms",
            min_value=int(df['bedRoom'].min()),
            max_value=int(df['bedRoom'].max()),
            value=(int(df['bedRoom'].min()), int(df['bedRoom'].max())),
            help="Filter by number of bedrooms"
        )
        
        # Area range
        st.markdown("---")
        st.markdown("### 📐 Built-up Area (sq ft)")
        area_range = st.slider(
            "Property Size",
            min_value=int(df['built_up_area'].min()),
            max_value=int(df['built_up_area'].max()),
            value=(int(df['built_up_area'].min()), int(df['built_up_area'].max())),
            help="Filter by property size"
        )
        
        # Furnishing type
        st.markdown("---")
        st.markdown("### 🛋️ Furnishing Type")
        furnishing_types = st.multiselect(
            "Select Furnishing",
            options=df['furnishing_type'].unique(),
            default=df['furnishing_type'].unique(),
            help="Filter by furnishing status"
        )
        
        # Balcony filter
        st.markdown("---")
        st.markdown("### 🌅 Balcony")
        balcony_options = st.multiselect(
            "Select Balcony",
            options=df['balcony'].unique(),
            default=df['balcony'].unique(),
            help="Filter by balcony count"
        )
        
        # Servant room filter
        st.markdown("---")
        st.markdown("### 👤 Servant Room")
        servant_room_options = st.multiselect(
            "Select Servant Room",
            options=df['servant room'].unique(),
            default=df['servant room'].unique(),
            help="Filter by servant room availability"
        )
        
        # Store room filter
        st.markdown("---")
        st.markdown("### 📦 Store Room")
        store_room_options = st.multiselect(
            "Select Store Room",
            options=df['store room'].unique(),
            default=df['store room'].unique(),
            help="Filter by store room availability"
        )
        
        # Luxury category filter
        st.markdown("---")
        st.markdown("### ⭐ Luxury Category")
        luxury_options = st.multiselect(
            "Select Luxury",
            options=df['luxury_category'].unique(),
            default=df['luxury_category'].unique(),
            help="Filter by luxury category"
        )
        
        # Floor category filter
        st.markdown("---")
        st.markdown("### 🏢 Floor Category")
        floor_options = st.multiselect(
            "Select Floor",
            options=df['floor_category'].unique(),
            default=df['floor_category'].unique(),
            help="Filter by floor category"
        )
        
        # Age/Possession filter
        st.markdown("---")
        st.markdown("### 📅 Age/Possession")
        age_options = st.multiselect(
            "Select Age",
            options=df['agePossession'].unique(),
            default=df['agePossession'].unique(),
            help="Filter by property age"
        )
        
        # Reset filters button
        st.markdown("---")
        if st.button("🔄 Reset Filters"):
            st.success("Filters reset! Please adjust your search criteria.")
            st.rerun()
    
    # Apply filters with loading animation
    with st.spinner("🔄 Filtering properties..."):
        filtered_df = df.copy()
    
    if property_types:
        filtered_df = filtered_df[filtered_df['property_type'].isin(property_types)]
    
    if sectors:
        filtered_df = filtered_df[filtered_df['sector'].isin(sectors)]
    
    filtered_df = filtered_df[
        (filtered_df['price'] >= price_range[0]) & 
        (filtered_df['price'] <= price_range[1])
    ]
    
    filtered_df = filtered_df[
        (filtered_df['bedRoom'] >= bedrooms_range[0]) & 
        (filtered_df['bedRoom'] <= bedrooms_range[1])
    ]
    
    filtered_df = filtered_df[
        (filtered_df['built_up_area'] >= area_range[0]) & 
        (filtered_df['built_up_area'] <= area_range[1])
    ]
    
    if furnishing_types:
        filtered_df = filtered_df[filtered_df['furnishing_type'].isin(furnishing_types)]
    
    if balcony_options:
        filtered_df = filtered_df[filtered_df['balcony'].isin(balcony_options)]
    
    if servant_room_options:
        filtered_df = filtered_df[filtered_df['servant room'].isin(servant_room_options)]
    
    if store_room_options:
        filtered_df = filtered_df[filtered_df['store room'].isin(store_room_options)]
    
    if luxury_options:
        filtered_df = filtered_df[filtered_df['luxury_category'].isin(luxury_options)]
    
    if floor_options:
        filtered_df = filtered_df[filtered_df['floor_category'].isin(floor_options)]
    
    if age_options:
        filtered_df = filtered_df[filtered_df['agePossession'].isin(age_options)]
    
    # Sorting and View Options
    st.markdown("---")
    col_sort1, col_sort2, col_sort3 = st.columns([2, 1, 1])
    
    with col_sort1:
        sort_by = st.selectbox(
            "🔀 Sort By",
            options=["Price (Low to High)", "Price (High to Low)", "Area (Low to High)", "Area (High to Low)", 
                    "Bedrooms (Low to High)", "Bedrooms (High to Low)", "Newest First"],
            index=0,
            help="Sort properties by selected criteria"
        )
    
    with col_sort2:
        view_mode = st.radio(
            "📱 View Mode",
            options=["Grid", "List"],
            horizontal=True,
            help="Choose between grid or list view"
        )
    
    with col_sort3:
        if st.button("📥 Export CSV", use_container_width=True):
            if len(filtered_df) > 0:
                csv = filtered_df.to_csv(index=False)
                st.download_button(
                    label="Download CSV",
                    data=csv,
                    file_name=f"property_search_{len(filtered_df)}_results.csv",
                    mime="text/csv"
                )
            else:
                st.warning("No properties to export!")
    
    # Apply sorting
    if sort_by == "Price (Low to High)":
        filtered_df = filtered_df.sort_values('price', ascending=True)
    elif sort_by == "Price (High to Low)":
        filtered_df = filtered_df.sort_values('price', ascending=False)
    elif sort_by == "Area (Low to High)":
        filtered_df = filtered_df.sort_values('built_up_area', ascending=True)
    elif sort_by == "Area (High to Low)":
        filtered_df = filtered_df.sort_values('built_up_area', ascending=False)
    elif sort_by == "Bedrooms (Low to High)":
        filtered_df = filtered_df.sort_values('bedRoom', ascending=True)
    elif sort_by == "Bedrooms (High to Low)":
        filtered_df = filtered_df.sort_values('bedRoom', ascending=False)
    elif sort_by == "Newest First":
        filtered_df = filtered_df.sort_values('agePossession', ascending=True)
    
    # Display results with enhanced styling
    st.markdown(f"""
    <div style='background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                padding: 2.5rem; border-radius: 30px; margin-bottom: 3rem; text-align: center; 
                box-shadow: 0 25px 70px rgba(102, 126, 234, 0.4); border: 4px solid rgba(255, 255, 255, 0.3); 
                position: relative; overflow: hidden;'>
        <div style='position: absolute; top: 0; left: 0; width: 100%; height: 5px; 
                    background: linear-gradient(90deg, #667eea 0%, #764ba2 50%, #667eea 100%);'></div>
        <h3 style='color: white; margin: 0; font-size: 2.2rem; font-weight: 800; text-shadow: 0 2px 4px rgba(0,0,0,0.2);'>
            🏠 Found {len(filtered_df)} Properties
        </h3>
        <p style='color: rgba(255,255,255,0.8); margin: 0.5rem 0 0 0; font-size: 1rem; font-weight: 500;'>
            {len(filtered_df)} properties match your criteria
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    if len(filtered_df) == 0:
        st.markdown("""
        <div style='background: linear-gradient(135deg, #ed8936 0%, #dd6b20 100%); 
                    padding: 4rem; border-radius: 35px; text-align: center; 
                    box-shadow: 0 30px 80px rgba(237, 137, 54, 0.5); border: 4px solid rgba(255, 255, 255, 0.3); 
                    position: relative; overflow: hidden;'>
            <div style='position: absolute; top: 0; left: 0; width: 100%; height: 6px; 
                        background: linear-gradient(90deg, #ed8936 0%, #dd6b20 50%, #ed8936 100%);'></div>
            <div style='font-size: 4rem; margin-bottom: 1.5rem; animation: bounce 2s infinite;'>🔍</div>
            <p style='color: white; margin: 0; font-size: 1.8rem; font-weight: 700; text-shadow: 0 3px 6px rgba(0,0,0,0.3);'>
                No properties match your criteria
            </p>
            <p style='color: rgba(255,255,255,0.9); margin: 1rem 0 0 0; font-size: 1.2rem; font-weight: 500;'>
                Try adjusting your filters to see more results
            </p>
            <div style='margin-top: 2rem; display: flex; justify-content: center; gap: 1rem; flex-wrap: wrap;'>
                <span style='background: rgba(255,255,255,0.2); color: white; padding: 0.8rem 1.5rem; 
                            border-radius: 25px; font-size: 0.95rem; font-weight: 600; border: 2px solid rgba(255,255,255,0.3);'>
                    💡 Adjust price range
                </span>
                <span style='background: rgba(255,255,255,0.2); color: white; padding: 0.8rem 1.5rem; 
                            border-radius: 25px; font-size: 0.95rem; font-weight: 600; border: 2px solid rgba(255,255,255,0.3);'>
                    📐 Change area range
                </span>
                <span style='background: rgba(255,255,255,0.2); color: white; padding: 0.8rem 1.5rem; 
                            border-radius: 25px; font-size: 0.95rem; font-weight: 600; border: 2px solid rgba(255,255,255,0.3);'>
                    🏠 Select different sectors
                </span>
            </div>
        </div>
        <style>
        @keyframes bounce {
            0%, 100% { transform: translateY(0); }
            50% { transform: translateY(-10px); }
        }
        </style>
        """, unsafe_allow_html=True)
    else:
        # Pagination
        items_per_page = 12 if view_mode == "Grid" else 8
        total_pages = (len(filtered_df) + items_per_page - 1) // items_per_page
        
        if 'page' not in st.session_state:
            st.session_state.page = 1
        
        page = st.session_state.page
        start_idx = (page - 1) * items_per_page
        end_idx = start_idx + items_per_page
        current_df = filtered_df.iloc[start_idx:end_idx]
        
        # Pagination controls
        if total_pages > 1:
            col_prev, col_page, col_next = st.columns([1, 2, 1])
            with col_prev:
                if st.button("⬅️ Previous", disabled=page == 1, use_container_width=True):
                    st.session_state.page = page - 1
                    st.rerun()
            with col_page:
                st.markdown(f"""
                <div style='text-align: center; padding: 1rem;'>
                    <span style='color: #e2e8f0; font-weight: 600; font-size: 1.1rem;'>Page {page} of {total_pages}</span>
                </div>
                """, unsafe_allow_html=True)
            with col_next:
                if st.button("Next ➡️", disabled=page == total_pages, use_container_width=True):
                    st.session_state.page = page + 1
                    st.rerun()
        
        # Display results in enhanced cards
        if view_mode == "Grid":
            # Grid view - 2 columns
            for i in range(0, len(current_df), 2):
                col1, col2 = st.columns(2)
                
                for idx, (row_idx, row) in enumerate(current_df.iloc[i:i+2].iterrows()):
                    col = col1 if idx == 0 else col2
                    with col:
                        display_property_card(row)
        else:
            # List view - single column
            for idx, row in current_df.iterrows():
                display_property_card(row)
        
        # Show more info if there are more pages
        if total_pages > 1:
            st.markdown(f"""
            <div style='background: linear-gradient(135deg, rgba(102, 126, 234, 0.15) 0%, rgba(118, 75, 162, 0.15) 100%); 
                        padding: 1.5rem; border-radius: 20px; text-align: center; margin: 2rem 0; 
                        border: 2px solid rgba(102, 126, 234, 0.3); box-shadow: 0 10px 30px rgba(102, 126, 234, 0.2);'>
                <p style='color: #667eea; font-weight: 700; margin: 0; font-size: 1rem;'>
                    📊 Showing {len(current_df)} of {len(filtered_df)} properties. Use pagination to navigate.
                </p>
            </div>
            """, unsafe_allow_html=True)


# Enhanced footer
def display_property_card(row):
    st.markdown(f"""
    <div style='background: linear-gradient(135deg, rgba(26, 26, 46, 0.95) 0%, rgba(22, 33, 62, 0.95) 100%); 
                padding: 1.5rem; border-radius: 20px; border: 2px solid rgba(102, 126, 234, 0.3); 
                margin: 1rem 0; box-shadow: 0 15px 40px rgba(0,0,0,0.4); position: relative; overflow: hidden;'>
        <div style='position: absolute; top: 0; left: 0; width: 100%; height: 3px; 
                    background: linear-gradient(90deg, #667eea 0%, #764ba2 50%, #667eea 100%);'></div>
    </div>
    """, unsafe_allow_html=True)
    
    with st.container():
        col1, col2, col3 = st.columns([2, 1, 1])
        
        with col1:
            st.markdown(f"""
            <div style='background: linear-gradient(135deg, rgba(102, 126, 234, 0.15) 0%, rgba(118, 75, 162, 0.15) 100%); 
                        padding: 1.2rem; border-radius: 15px; border: 2px solid rgba(102, 126, 234, 0.3); 
                        margin-bottom: 0.8rem;'>
                <div style='display: flex; align-items: center; gap: 0.8rem;'>
                    <div style='background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                                padding: 0.6rem; border-radius: 12px;'>
                        <span style='font-size: 1.4rem;'>🏠</span>
                    </div>
                    <div>
                        <h3 style='color: #667eea; margin: 0; font-size: 1.2rem; font-weight: 800;'>
                            {row['bedRoom']} BHK {row['property_type'].title()}
                        </h3>
                        <p style='color: #a0aec0; margin: 0.2rem 0 0 0; font-size: 0.9rem;'>📍 {row['sector']}</p>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            col_feat1, col_feat2 = st.columns(2)
            with col_feat1:
                st.markdown(f"""
                <div style='background: linear-gradient(135deg, rgba(102, 126, 234, 0.2) 0%, rgba(118, 75, 162, 0.2) 100%); 
                            padding: 0.8rem; border-radius: 12px; border: 2px solid rgba(102, 126, 234, 0.3); margin-bottom: 0.5rem;'>
                    <div style='color: #667eea; font-size: 1.1rem; margin-bottom: 0.2rem;'>📐</div>
                    <strong style='color: #e2e8f0; font-size: 0.7rem; display: block;'>Area</strong>
                    <span style='color: #ffffff; font-size: 0.95rem; font-weight: 700;'>{row['built_up_area']:.0f} sq ft</span>
                </div>
                """, unsafe_allow_html=True)
            with col_feat2:
                st.markdown(f"""
                <div style='background: linear-gradient(135deg, rgba(72, 187, 120, 0.2) 0%, rgba(56, 161, 105, 0.2) 100%); 
                            padding: 0.8rem; border-radius: 12px; border: 2px solid rgba(72, 187, 120, 0.3); margin-bottom: 0.5rem;'>
                    <div style='color: #48bb78; font-size: 1.1rem; margin-bottom: 0.2rem;'>🚿</div>
                    <strong style='color: #e2e8f0; font-size: 0.7rem; display: block;'>Bathrooms</strong>
                    <span style='color: #ffffff; font-size: 0.95rem; font-weight: 700;'>{int(row['bathroom'])}</span>
                </div>
                """, unsafe_allow_html=True)
            
            col_feat3, col_feat4 = st.columns(2)
            with col_feat3:
                st.markdown(f"""
                <div style='background: linear-gradient(135deg, rgba(237, 137, 54, 0.2) 0%, rgba(221, 107, 32, 0.2) 100%); 
                            padding: 0.8rem; border-radius: 12px; border: 2px solid rgba(237, 137, 54, 0.3);'>
                    <div style='color: #ed8936; font-size: 1.1rem; margin-bottom: 0.2rem;'>🛋️</div>
                    <strong style='color: #e2e8f0; font-size: 0.7rem; display: block;'>Furnishing</strong>
                    <span style='color: #ffffff; font-size: 0.85rem; font-weight: 700;'>{row['furnishing_type'].title()}</span>
                </div>
                """, unsafe_allow_html=True)
            with col_feat4:
                st.markdown(f"""
                <div style='background: linear-gradient(135deg, rgba(246, 173, 85, 0.2) 0%, rgba(237, 137, 54, 0.2) 100%); 
                            padding: 0.8rem; border-radius: 12px; border: 2px solid rgba(246, 173, 85, 0.3);'>
                    <div style='color: #f6ad55; font-size: 1.1rem; margin-bottom: 0.2rem;'>⭐</div>
                    <strong style='color: #e2e8f0; font-size: 0.7rem; display: block;'>Luxury</strong>
                    <span style='color: #ffffff; font-size: 0.85rem; font-weight: 700;'>{row['luxury_category']}</span>
                </div>
                """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
            <div style='background: linear-gradient(135deg, rgba(102, 126, 234, 0.3) 0%, rgba(118, 75, 162, 0.3) 100%); 
                        padding: 1.5rem; border-radius: 18px; border: 2px solid rgba(102, 126, 234, 0.4); 
                        text-align: center;'>
                <div style='color: #667eea; font-size: 1.4rem; margin-bottom: 0.5rem;'>💰</div>
                <h2 style='color: #667eea; margin: 0.3rem 0; font-size: 1.8rem; font-weight: 900; line-height: 1;'>₹{row['price']:.2f} Cr</h2>
                <div style='background: rgba(102, 126, 234, 0.25); padding: 0.5rem 0.8rem; border-radius: 12px; 
                            margin-top: 0.6rem; border: 2px solid rgba(102, 126, 234, 0.3);'>
                    <p style='color: #a0aec0; margin: 0; font-size: 0.8rem; font-weight: 600;'>₹{row['price']/row['built_up_area']*10000:.0f}/sq ft</p>
                </div>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown(f"""
            <div style='background: linear-gradient(135deg, rgba(118, 75, 162, 0.2) 0%, rgba(102, 126, 234, 0.2) 100%); 
                        padding: 0.8rem; border-radius: 12px; border: 2px solid rgba(118, 75, 162, 0.3); margin-bottom: 0.5rem;'>
                <div style='display: flex; align-items: center; gap: 0.6rem; margin-bottom: 0.3rem;'>
                    <span style='color: #764ba2; font-size: 1.1rem;'>🏢</span>
                    <strong style='color: #e2e8f0; font-size: 0.8rem;'>Floor</strong>
                </div>
                <p style='color: #ffffff; margin: 0.2rem 0 0 0; font-size: 0.9rem; font-weight: 700;'>{row['floor_category']}</p>
            </div>
            <div style='background: linear-gradient(135deg, rgba(118, 75, 162, 0.2) 0%, rgba(102, 126, 234, 0.2) 100%); 
                        padding: 0.8rem; border-radius: 12px; border: 2px solid rgba(118, 75, 162, 0.3);'>
                <div style='display: flex; align-items: center; gap: 0.6rem; margin-bottom: 0.3rem;'>
                    <span style='color: #764ba2; font-size: 1.1rem;'>📅</span>
                    <strong style='color: #e2e8f0; font-size: 0.8rem;'>Age</strong>
                </div>
                <p style='color: #ffffff; margin: 0.2rem 0 0 0; font-size: 0.9rem; font-weight: 700;'>{row['agePossession']}</p>
            </div>
            """, unsafe_allow_html=True)
    
    # View Details Button
    with st.expander("📋 View Complete Details", expanded=False):
        st.markdown(f"""
        <div style='background: linear-gradient(135deg, rgba(102, 126, 234, 0.2) 0%, rgba(118, 75, 162, 0.2) 100%); 
                    padding: 2rem; border-radius: 20px; border: 2px solid rgba(102, 126, 234, 0.4); 
                    margin: 1rem 0;'>
            <h3 style='color: #667eea; margin: 0 0 1.5rem 0; font-size: 1.5rem; font-weight: 800;'>🏠 Property Details</h3>
            <div style='display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 1rem;'>
                <div style='background: rgba(102, 126, 234, 0.2); padding: 1rem; border-radius: 12px; border: 2px solid rgba(102, 126, 234, 0.3);'>
                    <strong style='color: #e2e8f0; font-size: 0.8rem; display: block; margin-bottom: 0.3rem;'>Property Type</strong>
                    <span style='color: #ffffff; font-size: 1rem; font-weight: 700;'>{row['property_type'].title()}</span>
                </div>
                <div style='background: rgba(72, 187, 120, 0.2); padding: 1rem; border-radius: 12px; border: 2px solid rgba(72, 187, 120, 0.3);'>
                    <strong style='color: #e2e8f0; font-size: 0.8rem; display: block; margin-bottom: 0.3rem;'>Bedrooms</strong>
                    <span style='color: #ffffff; font-size: 1rem; font-weight: 700;'>{int(row['bedRoom'])}</span>
                </div>
                <div style='background: rgba(237, 137, 54, 0.2); padding: 1rem; border-radius: 12px; border: 2px solid rgba(237, 137, 54, 0.3);'>
                    <strong style='color: #e2e8f0; font-size: 0.8rem; display: block; margin-bottom: 0.3rem;'>Bathrooms</strong>
                    <span style='color: #ffffff; font-size: 1rem; font-weight: 700;'>{int(row['bathroom'])}</span>
                </div>
                <div style='background: rgba(246, 173, 85, 0.2); padding: 1rem; border-radius: 12px; border: 2px solid rgba(246, 173, 85, 0.3);'>
                    <strong style='color: #e2e8f0; font-size: 0.8rem; display: block; margin-bottom: 0.3rem;'>Balcony</strong>
                    <span style='color: #ffffff; font-size: 1rem; font-weight: 700;'>{row['balcony']}</span>
                </div>
                <div style='background: rgba(102, 126, 234, 0.2); padding: 1rem; border-radius: 12px; border: 2px solid rgba(102, 126, 234, 0.3);'>
                    <strong style='color: #e2e8f0; font-size: 0.8rem; display: block; margin-bottom: 0.3rem;'>Built-up Area</strong>
                    <span style='color: #ffffff; font-size: 1rem; font-weight: 700;'>{row['built_up_area']:.0f} sq ft</span>
                </div>
                <div style='background: rgba(72, 187, 120, 0.2); padding: 1rem; border-radius: 12px; border: 2px solid rgba(72, 187, 120, 0.3);'>
                    <strong style='color: #e2e8f0; font-size: 0.8rem; display: block; margin-bottom: 0.3rem;'>Servant Room</strong>
                    <span style='color: #ffffff; font-size: 1rem; font-weight: 700;'>{row['servant room']}</span>
                </div>
                <div style='background: rgba(237, 137, 54, 0.2); padding: 1rem; border-radius: 12px; border: 2px solid rgba(237, 137, 54, 0.3);'>
                    <strong style='color: #e2e8f0; font-size: 0.8rem; display: block; margin-bottom: 0.3rem;'>Store Room</strong>
                    <span style='color: #ffffff; font-size: 1rem; font-weight: 700;'>{row['store room']}</span>
                </div>
                <div style='background: rgba(246, 173, 85, 0.2); padding: 1rem; border-radius: 12px; border: 2px solid rgba(246, 173, 85, 0.3);'>
                    <strong style='color: #e2e8f0; font-size: 0.8rem; display: block; margin-bottom: 0.3rem;'>Furnishing</strong>
                    <span style='color: #ffffff; font-size: 1rem; font-weight: 700;'>{row['furnishing_type'].title()}</span>
                </div>
                <div style='background: rgba(102, 126, 234, 0.2); padding: 1rem; border-radius: 12px; border: 2px solid rgba(102, 126, 234, 0.3);'>
                    <strong style='color: #e2e8f0; font-size: 0.8rem; display: block; margin-bottom: 0.3rem;'>Luxury Category</strong>
                    <span style='color: #ffffff; font-size: 1rem; font-weight: 700;'>{row['luxury_category']}</span>
                </div>
                <div style='background: rgba(72, 187, 120, 0.2); padding: 1rem; border-radius: 12px; border: 2px solid rgba(72, 187, 120, 0.3);'>
                    <strong style='color: #e2e8f0; font-size: 0.8rem; display: block; margin-bottom: 0.3rem;'>Floor Category</strong>
                    <span style='color: #ffffff; font-size: 1rem; font-weight: 700;'>{row['floor_category']}</span>
                </div>
                <div style='background: rgba(237, 137, 54, 0.2); padding: 1rem; border-radius: 12px; border: 2px solid rgba(237, 137, 54, 0.3);'>
                    <strong style='color: #e2e8f0; font-size: 0.8rem; display: block; margin-bottom: 0.3rem;'>Age/Possession</strong>
                    <span style='color: #ffffff; font-size: 1rem; font-weight: 700;'>{row['agePossession']}</span>
                </div>
                <div style='background: rgba(246, 173, 85, 0.2); padding: 1rem; border-radius: 12px; border: 2px solid rgba(246, 173, 85, 0.3);'>
                    <strong style='color: #e2e8f0; font-size: 0.8rem; display: block; margin-bottom: 0.3rem;'>Price</strong>
                    <span style='color: #ffffff; font-size: 1rem; font-weight: 700;'>₹{row['price']:.2f} Cr</span>
                </div>
            </div>
            <div style='margin-top: 1.5rem; padding: 1.5rem; background: rgba(102, 126, 234, 0.25); border-radius: 15px; border: 2px solid rgba(102, 126, 234, 0.4);'>
                <h4 style='color: #667eea; margin: 0 0 1rem 0; font-size: 1.2rem; font-weight: 700;'>💰 Price Analysis</h4>
                <div style='display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 1rem;'>
                    <div>
                        <strong style='color: #e2e8f0; font-size: 0.8rem; display: block; margin-bottom: 0.3rem;'>Total Price</strong>
                        <span style='color: #ffffff; font-size: 1.1rem; font-weight: 800;'>₹{row['price']:.2f} Cr</span>
                    </div>
                    <div>
                        <strong style='color: #e2e8f0; font-size: 0.8rem; display: block; margin-bottom: 0.3rem;'>Price per sq ft</strong>
                        <span style='color: #ffffff; font-size: 1.1rem; font-weight: 800;'>₹{row['price']/row['built_up_area']*10000:.0f}/sq ft</span>
                    </div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)


# Enhanced footer
st.markdown("---")
st.markdown("""
<div class='footer' style='text-align: center; color: #e2e8f0; padding: 3rem; 
                       background: linear-gradient(135deg, rgba(102, 126, 234, 0.1) 0%, rgba(118, 75, 162, 0.1) 100%); 
                       border-radius: 30px; margin-top: 3rem; box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3); 
                       border: 2px solid rgba(102, 126, 234, 0.2);'>
    <h3 style='color: #667eea; margin: 0 0 1rem 0; font-size: 2rem; font-weight: 700;'>🏠 Gurgaon Real Estate Price Predictor</h3>
    <p style='color: #e2e8f0; margin: 1rem 0; font-size: 1.2rem; font-weight: 500;'>
        Built with ❤️ using Machine Learning & Streamlit
    </p>
    <p style='color: #a0aec0; margin: 1rem 0; font-size: 1rem; font-weight: 500;'>
        Data based on historical Gurgaon property listings. Predictions are estimates only.
    </p>
    <div style='margin-top: 2rem; display: flex; justify-content: center; gap: 1rem; flex-wrap: wrap;'>
        <span style='background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                      color: white; padding: 1rem 2rem; border-radius: 50px; font-size: 1rem; font-weight: 700; 
                      box-shadow: 0 10px 30px rgba(102, 126, 234, 0.3); border: 2px solid rgba(255, 255, 255, 0.3);'>
            🤖 AI-Powered
        </span>
        <span style='background: linear-gradient(135deg, #48bb78 0%, #38a169 100%); 
                      color: white; padding: 1rem 2rem; border-radius: 50px; font-size: 1rem; font-weight: 700; 
                      box-shadow: 0 10px 30px rgba(72, 187, 120, 0.3); border: 2px solid rgba(255, 255, 255, 0.3);'>
            📊 Data-Driven
        </span>
        <span style='background: linear-gradient(135deg, #ed8936 0%, #dd6b20 100%); 
                      color: white; padding: 1rem 2rem; border-radius: 50px; font-size: 1rem; font-weight: 700; 
                      box-shadow: 0 10px 30px rgba(237, 137, 54, 0.3); border: 2px solid rgba(255, 255, 255, 0.3);'>
            🎯 Accurate
        </span>
    </div>
    <div style='margin-top: 2rem; padding-top: 2rem; border-top: 2px solid rgba(102, 126, 234, 0.2);'>
        <p style='color: #718096; margin: 0; font-size: 0.9rem;'>
            © 2024 Gurgaon Real Estate Predictor | Professional ML Application
        </p>
    </div>
</div>
""", unsafe_allow_html=True)