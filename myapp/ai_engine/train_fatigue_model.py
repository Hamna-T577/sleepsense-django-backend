
import pandas as pd
import joblib

from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    balanced_accuracy_score,
    classification_report,
    confusion_matrix
)

# Get folder location
BASE_DIR = Path(__file__).resolve().parent

# Dataset location
file_path = BASE_DIR / "dataset" / "fatigue_training_data.csv"

# Read dataset
data = pd.read_csv(file_path)

# Select input columns
X = data[
    [
        'avg_sleep_hours',
        'weekend_sleep_difference',
        'screen_time_hours'
    ]
]

# Select output column
y = data['daytime_sleepiness']

print("Total records:", len(data))

# Divide data into training and testing
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("Training records:", len(X_train))
print("Testing records:", len(X_test))

# Create Random Forest model
model = RandomForestClassifier(
    n_estimators=200,
    random_state=42,
    class_weight='balanced'
)

# Train the model
model.fit(X_train, y_train)

print("\nAI MODEL TRAINED SUCCESSFULLY")

# Predict test records
predictions = model.predict(X_test)

# Calculate accuracy
accuracy = accuracy_score(y_test, predictions)

balanced_accuracy = balanced_accuracy_score(
    y_test,
    predictions
)

print("\n========== MODEL PERFORMANCE ==========")

print("Accuracy:", round(accuracy * 100, 2), "%")

print(
    "Balanced Accuracy:",
    round(balanced_accuracy * 100, 2),
    "%"
)

# Classification report
print("\n========== CLASSIFICATION REPORT ==========")

print(
    classification_report(
        y_test,
        predictions,
        zero_division=0
    )
)

# Confusion matrix
print("\n========== CONFUSION MATRIX ==========")

print(confusion_matrix(y_test, predictions))

# Save trained model
model_path = BASE_DIR / "daytime_sleepiness_model.pkl"

joblib.dump(model, model_path)

print("\nMODEL SAVED SUCCESSFULLY")

print(model_path)
