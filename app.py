#!/usr/bin/env python3
"""
تطبيق Streamlit لنظام توصية المحاصيل
واجهة عربية بسيطة وجميلة
"""

import streamlit as st
import pandas as pd
import numpy as np
import joblib
import os
import plotly.express as px


# إعداد الصفحة
st.set_page_config(
    page_title="🌾 نظام توصية المحاصيل",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# CSS مخصص للتصميم
st.markdown("""
<style>
    .main {
        background-color: #f5f9f5;
    }
    .stApp {
        background-color: #f5f9f5;
    }
    h1 {
        color: #2e7d32;
        text-align: center;
        font-family: 'Arial', sans-serif;
    }
    .stButton>button {
        background-color: #2e7d32;
        color: white;
        border-radius: 10px;
        padding: 0.5rem 2rem;
        font-size: 1.1rem;
        font-weight: bold;
        border: none;
        width: 100%;
        transition: all 0.3s;
    }
    .stButton>button:hover {
        background-color: #1b5e20;
        transform: scale(1.02);
    }
    .result-box {
        background-color: #e8f5e9;
        border-radius: 15px;
        padding: 1.5rem;
        margin: 1rem 0;
        border: 2px solid #4caf50;
    }
    .recommendation-box {
        background-color: #fff3e0;
        border-radius: 10px;
        padding: 1rem;
        margin: 0.5rem 0;
        border-right: 4px solid #ff9800;
    }
    .metric-card {
        background-color: white;
        border-radius: 10px;
        padding: 1rem;
        box-shadow: 0 2px 5px rgba(0,0,0,0.1);
        text-align: center;
    }
    .input-label {
        font-weight: bold;
        color: #2e7d32;
    }
</style>
""", unsafe_allow_html=True)


@st.cache_resource
def load_model():
    """
    تحميل الموديل المحفوظ (مع التخزين المؤقت)
    """
    model_path = "crop_model.pkl"
    if not os.path.exists(model_path):
        return None
    try:
        model = joblib.load(model_path)
        return model
    except Exception as e:
        st.error(f"❌ خطأ في تحميل الموديل: {str(e)}")
        return None


def validate_inputs(N, P, K, temperature, humidity, ph, rainfall):
    """
    التحقق من صحة المدخلات
    """
    errors = []
    
    if N < 0 or N > 140:
        errors.append("النيتروجين (N) يجب أن يكون بين 0 و 140")
    if P < 0 or P > 145:
        errors.append("الفوسفور (P) يجب أن يكون بين 0 و 145")
    if K < 0 or K > 205:
        errors.append("البوتاسيوم (K) يجب أن يكون بين 0 و 205")
    if temperature < 0 or temperature > 50:
        errors.append("درجة الحرارة يجب أن تكون بين 0 و 50 درجة مئوية")
    if humidity < 0 or humidity > 100:
        errors.append("الرطوبة يجب أن تكون بين 0 و 100%")
    if ph < 0 or ph > 14:
        errors.append("درجة الحموضة (pH) يجب أن تكون بين 0 و 14")
    if rainfall < 0 or rainfall > 3000:
        errors.append("معدل الأمطار يجب أن يكون بين 0 و 3000 مم")
    
    return errors


def main():
    # العنوان
    st.markdown("<h1>🌾 نظام توصية المحاصيل</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; color: #666; font-size: 1.2rem;'>أدخل بيانات تربتك واحصل على أنسب محصول للزراعة</p>", unsafe_allow_html=True)
    st.markdown("---")
    
    # تحميل الموديل
    model = load_model()
    
    if model is None:
        st.error("❌ لم يتم العثور على الموديل المدرب!")
        st.info("💡 يرجى تشغيل `python train_model.py` أولاً لتدريب الموديل وحفظه")
        st.stop()
    
    # أعمدة المدخلات
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 🧪 العناصر الغذائية")
        N = st.number_input(
            "النيتروجين (N) - كجم/هكتار",
            min_value=0, max_value=140, value=90, step=1,
            help="نسبة النيتروجين في التربة"
        )
        P = st.number_input(
            "الفوسفور (P) - كجم/هكتار",
            min_value=0, max_value=145, value=42, step=1,
            help="نسبة الفوسفور في التربة"
        )
        K = st.number_input(
            "البوتاسيوم (K) - كجم/هكتار",
            min_value=0, max_value=205, value=43, step=1,
            help="نسبة البوتاسيوم في التربة"
        )
    
    with col2:
        st.markdown("### 🌤️ الظروف البيئية")
        temperature = st.number_input(
            "درجة الحرارة (°C)",
            min_value=0.0, max_value=50.0, value=25.0, step=0.1,
            help="متوسط درجة الحرارة"
        )
        humidity = st.number_input(
            "الرطوبة (%)",
            min_value=0.0, max_value=100.0, value=80.0, step=0.1,
            help="متوسط الرطوبة النسبية"
        )
        ph = st.number_input(
            "درجة الحموضة (pH)",
            min_value=0.0, max_value=14.0, value=6.5, step=0.1,
            help="حموضة التربة"
        )
        rainfall = st.number_input(
            "معدل الأمطار (مم)",
            min_value=0.0, max_value=3000.0, value=200.0, step=1.0,
            help="متوسط هطول الأمطار السنوي"
        )
    
    st.markdown("---")
    
    # زر التنبؤ
    col_btn1, col_btn2, col_btn3 = st.columns([1, 2, 1])
    with col_btn2:
        predict_btn = st.button("🔍 احسب أنسب محصول", use_container_width=True)
    
    if predict_btn:
        # التحقق من المدخلات
        errors = validate_inputs(N, P, K, temperature, humidity, ph, rainfall)
        
        if errors:
            for error in errors:
                st.error(f"⚠️ {error}")
        else:
            # إنشاء DataFrame للمدخلات
            input_data = pd.DataFrame([{
                'N': N, 'P': P, 'K': K,
                'temperature': temperature,
                'humidity': humidity,
                'ph': ph,
                'rainfall': rainfall
            }])
            
            try:
                # التنبؤ
                with st.spinner("🤔 جاري تحليل البيانات..."):
                    prediction = model.predict(input_data)[0]
                    probabilities = model.predict_proba(input_data)[0]
                
                # أفضل 3 ترشيحات
                crops = model.classes_
                top_3_idx = probabilities.argsort()[-3:][::-1]
                
                # عرض النتيجة الرئيسية
                st.markdown(f"""
                <div class="result-box">
                    <h2 style='color: #2e7d32; text-align: center; margin: 0;'>
                        ✅ أنسب محصول: <span style='color: #1b5e20;'>{prediction}</span>
                    </h2>
                </div>
                """, unsafe_allow_html=True)
                
                # أفضل 3 ترشيحات
                st.markdown("### 🏆 أفضل 3 ترشيحات")
                
                cols = st.columns(3)
                for idx, (col, i) in enumerate(zip(cols, top_3_idx)):
                    crop = crops[i]
                    confidence = probabilities[i] * 100
                    with col:
                        st.markdown(f"""
                        <div class="recommendation-box">
                            <h4 style='margin: 0; color: #e65100;'>#{idx + 1} {crop}</h4>
                            <p style='margin: 0.5rem 0 0 0; font-size: 1.5rem; font-weight: bold; color: #ff9800;'>
                                {confidence:.1f}%
                            </p>
                        </div>
                        """, unsafe_allow_html=True)
                
                # الرسم البياني
                st.markdown("### 📊 توزيع الاحتمالات")
                
                # إنشاء DataFrame للرسم
                chart_data = pd.DataFrame({
                    'المحصول': crops,
                    'الاحتمال (%)': probabilities * 100
                }).sort_values('الاحتمال (%)', ascending=True)
                
                # رسم بياني أفقي
                fig = px.bar(
                    chart_data,
                    x='الاحتمال (%)',
                    y='المحصول',
                    orientation='h',
                    color='الاحتمال (%)',
                    color_continuous_scale='Greens',
                    title='احتمالية كل محصول',
                    height=500
                )
                
                fig.update_layout(
                    plot_bgcolor='rgba(0,0,0,0)',
                    paper_bgcolor='rgba(0,0,0,0)',
                    font=dict(family="Arial", size=12),
                    title_font_size=16,
                    showlegend=False,
                    xaxis_title="الاحتمال (%)",
                    yaxis_title=""
                )
                
                fig.update_traces(
                    hovertemplate='<b>%{y}</b><br>الاحتمال: %{x:.1f}%<extra></extra>'
                )
                
                st.plotly_chart(fig, use_container_width=True)
                
                # نصيحة إضافية
                st.markdown("---")
                st.markdown(f"""
                <div style='background-color: #e3f2fd; border-radius: 10px; padding: 1rem; border-right: 4px solid #2196f3;'>
                    <h4 style='color: #1565c0; margin-top: 0;'>💡 نصيحة</h4>
                    <p style='margin: 0; color: #1565c0;'>
                        بناءً على بيانات التربة والمناخ المدخلة، يُنصح بزراعة <strong>{prediction}</strong> 
                        حيث حقق أعلى احتمال ({probabilities.max()*100:.1f}%). 
                        تأكد من مراعاة الظروف المحلية وموسم الزراعة المناسب.
                    </p>
                </div>
                """, unsafe_allow_html=True)
                
            except Exception as e:
                st.error(f"❌ حدث خطأ أثناء التنبؤ: {str(e)}")
                st.info("تأكد من أن الموديل تم تدريبه بشكل صحيح")


if __name__ == "__main__":
    main()