
def generate_recommendations(
        avg_sleep_hours,
        screen_time_hours,
        weekend_sleep_difference,
        physical_activity_hours=None,
        daily_routine=None,
        daytime_sleepiness_prediction=None,
        sleepiness_affects_daily_life=False,
        falls_asleep_during_day=False,
        sleepy_while_driving=False
):

    recommendations = []

    attention_level = "Normal"

    # 1. Sleep duration
    if avg_sleep_hours < 7:

        recommendations.append(
            "Your average sleep duration is relatively low. "
            "Try maintaining a consistent bedtime and "
            "getting sufficient sleep according to your age."
        )

    # 2. Screen time
    if screen_time_hours >= 6:

        recommendations.append(
            "Your screen time is high. Try reducing "
            "mobile and computer usage before bedtime."
        )

    # 3. Sleep regularity
    if abs(weekend_sleep_difference) >= 2:

        recommendations.append(
            "Your weekday and weekend sleep durations "
            "are different. Try maintaining a regular "
            "sleep schedule."
        )

    # 4. Physical activity
    if (
        physical_activity_hours is not None
        and physical_activity_hours < 0.5
    ):

        recommendations.append(
            "Your physical activity is relatively low. "
            "Consider including suitable physical "
            "activities in your daily routine."
        )

    # 5. Daily routine
    if daily_routine and daily_routine.lower() == "irregular":

        recommendations.append(
            "Your daily routine appears irregular. "
            "Try maintaining consistent daily habits."
        )

        attention_level = "Needs Attention"

    # 6. AI prediction
    if daytime_sleepiness_prediction == 1:

        recommendations.append(
            "The AI model has identified a possible "
            "daytime sleepiness pattern. This is an "
            "experimental prediction, not a medical diagnosis."
        )

        recommendations.append(
            "Monitor your daytime sleepiness. If you "
            "frequently fall asleep during the day or "
            "sleepiness affects your daily life, consult "
            "a healthcare professional."
        )

        if attention_level == "Normal":
            attention_level = "Needs Attention"

    # 7. Sleepiness affecting daily life
    if sleepiness_affects_daily_life:

        recommendations.append(
            "Your sleepiness is affecting your daily life. "
            "Please consult a qualified healthcare "
            "professional for proper assessment."
        )

        attention_level = "Consult Doctor"

    # 8. Unintentional daytime sleep
    if falls_asleep_during_day:

        recommendations.append(
            "You reported falling asleep unintentionally "
            "during the day. Please seek medical advice "
            "from a qualified healthcare professional."
        )

        attention_level = "Consult Doctor"

    # 9. Safety warning
    if sleepy_while_driving:

        recommendations.append(
            "SAFETY WARNING: Do not drive or operate "
            "machinery while sleepy. Arrange safe "
            "transport and seek professional advice."
        )

        attention_level = "Safety Warning"

    # 10. Default recommendation
    if len(recommendations) == 0:

        recommendations.append(
            "Your recorded habits did not trigger any "
            "of the current recommendation rules. "
            "Continue maintaining healthy sleep habits."
        )

    return {
        "attention_level": attention_level,
        "recommendations": recommendations
    }
