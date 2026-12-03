import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
import joblib
import os

def load_and_prepare_data(csv_path):
    df = pd.read_csv(csv_path)
    print(f"Loaded {len(df)} rows")
    print(f"Unique crops: {df['label'].nunique()}")
    
    features = ['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall']
    target = 'label'
    
    df = df.dropna(subset=features + [target])
    X = df[features]
    y = df[target]
    
    return X, y, features

def train_model(X, y, test_size=0.2, random_state=42):
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=random_state, stratify=y
    )
    
    model = RandomForestClassifier(
        n_estimators=200,
        random_state=random_state,
        n_jobs=-1
    )
    
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    
    print(f"Model accuracy: {accuracy * 100:.2f}%")
    print(classification_report(y_test, y_pred))
    
    return model, accuracy

def save_model(model, model_path):
    joblib.dump(model, model_path)
    print(f"Model saved to {model_path}")

def main():
    csv_path = "Crop_recommendation.csv"
    model_path = "crop_model.pkl"
    
    if not os.path.exists(csv_path):
        print(f"Data file not found: {csv_path}")
        return
    
    X, y, features = load_and_prepare_data(csv_path)
    model, accuracy = train_model(X, y)
    save_model(model, model_path)
    
    test_sample = pd.DataFrame([{
        'N': 90, 'P': 42, 'K': 43,
        'temperature': 25, 'humidity': 80, 'ph': 6.5, 'rainfall': 200
    }])
    prediction = model.predict(test_sample)[0]
    print(f"Test prediction: {prediction}")
    print(f"Training completed. Accuracy: {accuracy*100:.2f}%")

if __name__ == "__main__":
    main()