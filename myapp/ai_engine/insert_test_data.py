
from datetime import date, datetime, timedelta

from myapp.models import Users, Sleep_record, Activity_record

# Your test user ID
USER_ID = 3

user = Users.objects.get(id=USER_ID)

sleep_added = 0
activity_added = 0

# Generate 14 days of test records
for offset in range(13, -1, -1):

    record_date = date.today() - timedelta(days=offset)

    date_text = record_date.strftime('%Y-%m-%d')

    # Sleep information
    sleep_duration = [6.0, 6.5, 7.0, 7.5, 8.0][offset % 5]

    bedtime = datetime.combine(
        record_date,
        datetime.strptime('22:30', '%H:%M').time()
    )

    wakeup_time = bedtime + timedelta(hours=sleep_duration)

    # Insert sleep details
    if not Sleep_record.objects.filter(
        USERS=user,
        sleep_date=date_text
    ).exists():

        Sleep_record.objects.create(
            USERS=user,
            sleep_date=date_text,
            bedtime='22:30',
            wakeup_time=wakeup_time.strftime('%H:%M'),
            sleep_duration=str(sleep_duration)
        )

        sleep_added += 1

    # Activity information
    physical_activity = [0.5, 1.0, 1.5, 2.0][offset % 4]

    screen_time = [4.0, 4.5, 5.0, 5.5][offset % 4]

    daily_routine = (
        'Regular' if offset % 2 == 0 else 'Irregular'
    )

    # Insert activity details
    if not Activity_record.objects.filter(
        USERS=user,
        activity_date=date_text
    ).exists():

        Activity_record.objects.create(
            USERS=user,
            activity_date=date_text,
            physical_activity=str(physical_activity),
            screen_time=str(screen_time),
            daily_routine=daily_routine
        )

        activity_added += 1


print("\n========== TEST DATA INSERTED ==========")

print("User:", user.name)

print("Sleep records added:", sleep_added)

print("Activity records added:", activity_added)

print(
    "Total sleep records:",
    Sleep_record.objects.filter(USERS=user).count()
)

print(
    "Total activity records:",
    Activity_record.objects.filter(USERS=user).count()
)

print("\nTEST DATA INSERTION COMPLETED")
