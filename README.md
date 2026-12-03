# Crop Recommendation System

This is a machine learning project that recommends suitable crops based on soil and environmental conditions.

## About

The system uses a RandomForestClassifier trained on crop data to predict the best crop for given values. It shows the top recommendations with confidence scores.

## Features

- 7 input parameters: Nitrogen, Phosphorus, Potassium, Temperature, Humidity, pH, Rainfall
- Supports 22 different crops
- Web interface built with Streamlit
- Visualization of prediction probabilities

## How to Run

1. Install dependencies:
```
pip install -r requirements.txt
```

2. Train the model:
```
python train_model.py
```

3. Run the application:
```
streamlit run app.py
```

The app will be available at http://localhost:8501

## Project Files

- train_model.py - Script to train the machine learning model
- app.py - Streamlit web application
- Crop_recommendation.csv - Training dataset
- crop_model.pkl - Saved trained model
- requirements.txt - Required Python packages

## Model Information

- Algorithm: RandomForestClassifier
- Training accuracy: 99.55%
- Data split: 80% training / 20% testing
- 22 crop classes

## Deployment

To deploy on Streamlit Cloud, push the code to GitHub and connect the repository at share.streamlit.io.