# 🌾 Crop Recommendation System

A Machine Learning-based crop recommendation system that suggests the most suitable crop based on soil nutrients and environmental conditions.

## 📋 Description

This project uses a **RandomForestClassifier** trained on the Crop Recommendation Dataset to predict the best crop for given soil and climate conditions. The system provides:
- Top crop recommendation
- Top 3 crop suggestions with confidence scores
- Interactive probability visualization

## 🚀 Features

- **7 Input Features**: N, P, K, temperature, humidity, pH, rainfall
- **Multiple Crops**: Supports 22 different crops (rice, maize, chickpea, kidneybeans, pigeonpeas, mothbeans, mungbean, blackgram, lentil, pomegranate, banana, mango, grapes, watermelon, muskmelon, apple, orange, papaya, coconut, cotton, jute, coffee)
- **Interactive Web UI**: Built with Streamlit (Arabic interface)
- **Visualization**: Probability distribution bar chart using Plotly
- **Model Persistence**: Saved model using joblib

## 📦 Installation

1. **Clone the repository**
```bash
git clone <your-repo-url>
cd crop-recommender
```

2. **Create virtual environment** (recommended)
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

## 🏃 How to Run

### 1. Train the Model
```bash
python train_model.py
```
This will:
- Load `Crop_recommendation.csv`
- Train a RandomForestClassifier (80/20 split)
- Save the model as `crop_model.pkl`
- Display accuracy and classification report

### 2. Run the Streamlit App
```bash
streamlit run app.py
```
The app will open in your browser at `http://localhost:8501`

## 📁 Project Structure

```
crop-recommender/
├── train_model.py          # Model training script
├── app.py                  # Streamlit web application
├── requirements.txt        # Python dependencies
├── Crop_recommendation.csv # Training dataset
├── crop_model.pkl          # Trained model (generated)
├── .gitignore              # Git ignore rules
├── README.md               # This file
└── run_instructions.md     # Arabic run instructions
```

## 🔧 Model Details

- **Algorithm**: RandomForestClassifier
- **Estimators**: 200 trees
- **Split**: 80% training / 20% testing (stratified)
- **Features**: 7 (N, P, K, temperature, humidity, ph, rainfall)
- **Target**: Crop label (22 classes)

## 📊 Dataset

The dataset contains 2200+ samples with 7 features and 22 crop labels:
- **Soil Nutrients**: N (Nitrogen), P (Phosphorus), K (Potassium) in kg/hectare
- **Environmental**: Temperature (°C), Humidity (%), pH, Rainfall (mm)

## 🌐 Deployment on Streamlit Cloud

1. Push your code to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your GitHub repository
4. Set main file path: `app.py`
5. Deploy!

## 📝 Requirements

- Python 3.8+
- streamlit
- pandas
- numpy
- scikit-learn
- joblib
- plotly

## 🤝 Credits

- **Dataset**: Crop Recommendation Dataset from Kaggle
- **Algorithm**: Scikit-learn RandomForestClassifier
- **UI Framework**: Streamlit
- **Visualization**: Plotly

## 📄 License

This project is open source and available under the MIT License.

---

**Made with ❤️ for Agriculture & Machine Learning**