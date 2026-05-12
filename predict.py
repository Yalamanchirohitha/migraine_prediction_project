import joblib
import numpy as np

print("Loading model...")

model = joblib.load("migraine_model.pkl")

print("Model loaded successfully!")

def predict_migraine(data):

    prediction = model.predict([data])

    return prediction[0]

sample = [1, 0, 1, 0, 1]

print("Predicting...")

result = predict_migraine(sample)

print("Prediction:", result)