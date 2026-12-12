
from datetime import date, datetime, time, timedelta

from myapp.models import Users, Sleep_record, Activity_record

# Test user
USER_ID = 2

user = Users.objects.get(id=USER_ID)

updated_sleep = 0
updated_activity = 0

# Update the last 14 days
for offset in range(13, -1, -1):

    record_date = date.today() - timedelta(days=offset)

    date_text = record_date.strftime('%Y-%m-%d')

    # Weekdays: 5.5 hours
    # Weekends: 8 hours
    if record_date.weekday() < 5:
        sleep_duration = 5.5
    else:
        sleep_duration = 8.0

    bedtime = datetime.combine(
        record_date,
        time(22, 30)
    )

    wakeup_time = bedtime + timedelta(
        hours=sleep_duration
    )

    # Update sleep record
    obj, created = Sleep_record.objects.update_or_create(
        USERS=user,
        sleep_date=date_text,
        defaults={
            'bedtime': '22:30',
            'wakeup_time': wakeup_time.strftime('%H:%M'),
            'sleep_duration': str(sleep_duration)
        }
    )

    updated_sleep += 1

    # Update activity record
    obj, created = Activity_record.objects.update_or_create(
        USERS=user,
        activity_date=date_text,
        defaults={
            'physical_activity': '0.25',
            'screen_time': '7.0',
            'daily_routine': 'Irregular'
        }
    )

    updated_activity += 1


print("\n========== TEST DATA UPDATED ==========")

print("Test user:", user.name)

print("Sleep records updated:", updated_sleep)

print("Activity records updated:", updated_activity)

print("\nTEST DATA READY FOR RECOMMENDATION TEST")
