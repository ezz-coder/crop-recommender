#!/usr/bin/env python3
"""
سكريبت تدريب نموذج توصية المحاصيل
يقرأ بيانات Crop_recommendation.csv ويدرب RandomForestClassifier
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
import joblib
import os


def load_and_prepare_data(csv_path):
    """
    قراءة البيانات وإعدادها للتدريب
    """
    print("[INFO] Loading data...")
    df = pd.read_csv(csv_path)
    
    # Check data
    print(f"[OK] Loaded {len(df)} rows")
    print(f"[INFO] Number of unique crops: {df['label'].nunique()}")
    print(f"[INFO] Crops: {sorted(df['label'].unique())}")
    
    # Check for missing values
    features = ['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall']
    target = 'label'
    
    df = df.dropna(subset=features + [target])
    print(f"[OK] After removing missing values: {len(df)} rows")
    
    X = df[features]
    y = df[target]
    
    return X, y, features


def train_model(X, y, test_size=0.2, random_state=42):
    """
    تدريب نموذج RandomForest
    """
    print("\n[INFO] Splitting data (80% train / 20% test)...")
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=random_state, stratify=y
    )
    
    print(f"[INFO] Training samples: {len(X_train)}")
    print(f"[INFO] Test samples: {len(X_test)}")
    
    # Create model
    print("\n[INFO] Training RandomForestClassifier...")
    model = RandomForestClassifier(
        n_estimators=200,
        random_state=random_state,
        n_jobs=-1
    )
    
    model.fit(X_train, y_train)
    print("[OK] Training completed")
    
    # Evaluate model
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    
    print(f"\n[INFO] Model accuracy: {accuracy * 100:.2f}%")
    print("\n[INFO] Classification report:")
    print(classification_report(y_test, y_pred))
    
    return model, accuracy


def save_model(model, model_path):
    """
    Save model using joblib
    """
    print(f"\n[INFO] Saving model to {model_path}...")
    joblib.dump(model, model_path)
    print("[OK] Model saved successfully!")


def main():
    # مسارات الملفات
    csv_path = "Crop_recommendation.csv"
    model_path = "crop_model.pkl"
    
    # Check if data file exists
    if not os.path.exists(csv_path):
        print(f"[ERROR] Data file not found: {csv_path}")
        print("Make sure Crop_recommendation.csv exists in the same folder")
        return
    
    # Load and prepare data
    X, y, features = load_and_prepare_data(csv_path)
    
    # Train model
    model, accuracy = train_model(X, y)
    
    # Save model
    save_model(model, model_path)
    
    # Quick test
    print("\n[INFO] Quick test:")
    test_sample = pd.DataFrame([{
        'N': 90, 'P': 42, 'K': 43,
        'temperature': 25, 'humidity': 80, 'ph': 6.5, 'rainfall': 200
    }])
    prediction = model.predict(test_sample)[0]
    probabilities = model.predict_proba(test_sample)[0]
    
    print(f"Input: N=90, P=42, K=43, temp=25, humidity=80, ph=6.5, rainfall=200")
    print(f"Prediction: {prediction}")
    
    # Top 3 recommendations
    crops = model.classes_
    top_3_idx = probabilities.argsort()[-3:][::-1]
    print("\nTop 3 recommendations:")
    for i in top_3_idx:
        print(f"  - {crops[i]}: {probabilities[i]*100:.2f}%")
    
    print(f"\n[OK] Training completed successfully! Accuracy: {accuracy*100:.2f}%")
    print(f"[INFO] Model saved to: {model_path}")


if __name__ == "__main__":
    main()