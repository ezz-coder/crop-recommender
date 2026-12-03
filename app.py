import streamlit as st
import pandas as pd
import numpy as np
import joblib
import os
import plotly.express as px

st.set_page_config(
    page_title="Crop Recommendation System",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
    .stApp {
        background-color: #f8fafc;
    }
    h1 {
        color: #166534;
        text-align: center;
        font-weight: 600;
        margin-bottom: 0.5rem;
    }
    .stButton>button {
        background-color: #166534;
        color: white;
        border-radius: 8px;
        padding: 0.6rem 1.5rem;
        font-size: 1rem;
        font-weight: 500;
        border: none;
        width: 100%;
    }
    .stButton>button:hover {
        background-color: #15803d;
    }
    .result-container {
        background-color: #f0fdf4;
        border-radius: 12px;
        padding: 1.2rem;
        margin: 1rem 0;
        border-left: 4px solid #22c55e;
    }
    .crop-card {
        background-color: white;
        border-radius: 10px;
        padding: 1rem;
        box-shadow: 0 1px 3px rgba(0,0,0,0.1);
        text-align: center;
    }
    .confidence-score {
        font-size: 1.8rem;
        font-weight: bold;
        color: #166534;
    }
    .subtitle {
        color: #4b5563;
        text-align: center;
        font-size: 1rem;
        margin-bottom: 1.5rem;
    }
</style>
""", unsafe_allow_html=True)

@st.cache_resource
def load_model():
    model_path = "crop_model.pkl"
    if not os.path.exists(model_path):
        return None
    try:
        model = joblib.load(model_path)
        return model
    except Exception as e:
        return None

def validate_inputs(N, P, K, temperature, humidity, ph, rainfall):
    errors = []
    if N < 0 or N > 140:
        errors.append("N must be between 0 and 140")
    if P < 0 or P > 145:
        errors.append("P must be between 0 and 145")
    if K < 0 or K > 205:
        errors.append("K must be between 0 and 205")
    if temperature < 0 or temperature > 50:
        errors.append("Temperature must be between 0 and 50")
    if humidity < 0 or humidity > 100:
        errors.append("Humidity must be between 0 and 100")
    if ph < 0 or ph > 14:
        errors.append("pH must be between 0 and 14")
    if rainfall < 0 or rainfall > 3000:
        errors.append("Rainfall must be between 0 and 3000")
    return errors

def main():
    st.markdown("<h1>Crop Recommendation System</h1>", unsafe_allow_html=True)
    st.markdown("<p class='subtitle'>Enter soil and environmental parameters to get crop recommendations</p>", unsafe_allow_html=True)
    st.markdown("---")
    
    model = load_model()
    
    if model is None:
        st.error("Model not found. Please train the model first.")
        st.stop()
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Soil Nutrients")
        N = st.number_input("Nitrogen (kg/ha)", min_value=0, max_value=140, value=90, step=1)
        P = st.number_input("Phosphorus (kg/ha)", min_value=0, max_value=145, value=42, step=1)
        K = st.number_input("Potassium (kg/ha)", min_value=0, max_value=205, value=43, step=1)
    
    with col2:
        st.subheader("Environmental Conditions")
        temperature = st.number_input("Temperature (°C)", min_value=0.0, max_value=50.0, value=25.0, step=0.1)
        humidity = st.number_input("Humidity (%)", min_value=0.0, max_value=100.0, value=80.0, step=0.1)
        ph = st.number_input("pH Level", min_value=0.0, max_value=14.0, value=6.5, step=0.1)
        rainfall = st.number_input("Rainfall (mm)", min_value=0.0, max_value=3000.0, value=200.0, step=1.0)
    
    st.markdown("---")
    
    col_btn1, col_btn2, col_btn3 = st.columns([1, 2, 1])
    with col_btn2:
        predict_btn = st.button("Get Recommendation", use_container_width=True)
    
    if predict_btn:
        errors = validate_inputs(N, P, K, temperature, humidity, ph, rainfall)
        
        if errors:
            for error in errors:
                st.error(error)
        else:
            input_data = pd.DataFrame([{
                'N': N, 'P': P, 'K': K,
                'temperature': temperature,
                'humidity': humidity,
                'ph': ph,
                'rainfall': rainfall
            }])
            
            try:
                with st.spinner("Calculating..."):
                    prediction = model.predict(input_data)[0]
                    probabilities = model.predict_proba(input_data)[0]
                
                crops = model.classes_
                top_3_idx = probabilities.argsort()[-3:][::-1]
                
                st.markdown(f"""
                <div class="result-container">
                    <h3 style='margin: 0; color: #166534; text-align: center;'>
                        Recommended: <strong>{prediction}</strong>
                    </h3>
                </div>
                """, unsafe_allow_html=True)
                
                st.subheader("Top Recommendations")
                
                cols = st.columns(3)
                for idx, (col, i) in enumerate(zip(cols, top_3_idx)):
                    crop = crops[i]
                    confidence = probabilities[i] * 100
                    with col:
                        st.markdown(f"""
                        <div class="crop-card">
                            <p style='margin: 0; font-size: 0.9rem; color: #64748b;'>Rank {idx + 1}</p>
                            <h4 style='margin: 0.3rem 0; color: #1e293b;'>{crop}</h4>
                            <p class='confidence-score'>{confidence:.1f}%</p>
                        </div>
                        """, unsafe_allow_html=True)
                
                st.subheader("Prediction Probabilities")
                
                chart_data = pd.DataFrame({
                    'Crop': crops,
                    'Probability (%)': probabilities * 100
                }).sort_values('Probability (%)', ascending=True)
                
                fig = px.bar(
                    chart_data,
                    x='Probability (%)',
                    y='Crop',
                    orientation='h',
                    color='Probability (%)',
                    color_continuous_scale='Greens',
                    height=450
                )
                
                fig.update_layout(
                    plot_bgcolor='rgba(0,0,0,0)',
                    paper_bgcolor='rgba(0,0,0,0)',
                    font=dict(size=12),
                    showlegend=False,
                    xaxis_title="Probability (%)",
                    yaxis_title=""
                )
                
                st.plotly_chart(fig, use_container_width=True)
                
            except Exception as e:
                st.error(f"Prediction error: {str(e)}")

if __name__ == "__main__":
    main()