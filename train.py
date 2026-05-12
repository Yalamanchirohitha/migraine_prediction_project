from sklearn.ensemble import RandomForestClassifier
import joblib

# Sample training data
X = [
    [1, 0, 1, 0, 1],
    [0, 1, 0, 1, 0],
    [1, 1, 1, 0, 1],
    [0, 0, 0, 1, 0]
]

# Labels
y = [1, 0, 1, 0]

# Create model
model = RandomForestClassifier()

# Train model
model.fit(X, y)

# Save model
joblib.dump(model, "migraine_model.pkl")

print("Model trained and saved successfully!")