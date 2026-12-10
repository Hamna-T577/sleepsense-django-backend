
import pandas as pd
import joblib

from pathlib import Path

# Find the AI model
BASE_DIR = Path(__file__).resolve().parent

model_path = BASE_DIR / "daytime_sleepiness_model.pkl"

# Load the trained AI model
model = joblib.load(model_path)


def predict_daytime_sleepiness(
        avg_sleep_hours,
        weekend_sleep_difference,
        screen_time_hours
):

    # Convert inputs into numbers
    avg_sleep_hours = float(avg_sleep_hours)
    weekend_sleep_difference = float(weekend_sleep_difference)
    screen_time_hours = float(screen_time_hours)

    # Check input values
    if not 0 < avg_sleep_hours <= 24:
        raise ValueError("Invalid average sleep hours")

    if not -24 <= weekend_sleep_difference <= 24:
        raise ValueError("Invalid weekend sleep difference")

    if not 0 <= screen_time_hours <= 24:
        raise ValueError("Invalid screen time")

    # Prepare information for AI
    input_data = pd.DataFrame([{
        'avg_sleep_hours': avg_sleep_hours,
        'weekend_sleep_difference': weekend_sleep_difference,
        'screen_time_hours': screen_time_hours
    }])

    # Predict using trained model
    prediction = int(model.predict(input_data)[0])

    # Get estimated probability of class 1
    probabilities = model.predict_proba(input_data)[0]

    class_1_index = list(model.classes_).index(1)

    sleepiness_probability = float(
        probabilities[class_1_index]
    )

    # Prepare result
    if prediction == 1:
        result = "Daytime Sleepiness"
    else:
        result = "No Daytime Sleepiness"

    return {
        'prediction': prediction,
        'result': result,
        'probability': round(
            sleepiness_probability * 100, 2
        )
    }


# Test the prediction function
if __name__ == "__main__":

    result = predict_daytime_sleepiness(
        avg_sleep_hours=7.0,
        weekend_sleep_difference=2.0,
        screen_time_hours=6.0
    )

    print("\n========== AI PREDICTION ==========")

    print("Prediction:", result['prediction'])
    print("Result:", result['result'])

    print(
        "Class 1 estimated probability:",
        result['probability'], "%"
    )
