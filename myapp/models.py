from django.db import models

# Create your models here.
from django.contrib.auth.models import User




class Users(models.Model):
    name=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    phone=models.CharField(max_length=100)
    place=models.CharField(max_length=100)
    post=models.CharField(max_length=100)
    pin=models.CharField(max_length=100)
    photo=models.CharField(max_length=100)
    latitude = models.CharField(max_length=100)
    longitude = models.CharField(max_length=100)
    LOGIN=models.ForeignKey(User,on_delete=models.CASCADE)



class Mentors(models.Model):
    name=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    phone=models.CharField(max_length=100)
    place=models.CharField(max_length=100)
    post=models.CharField(max_length=100)
    pin=models.CharField(max_length=100)
    photo=models.CharField(max_length=100)
    latitude=models.CharField(max_length=100)
    longitude=models.CharField(max_length=100)
    status=models.CharField(max_length=100)
    LOGIN=models.ForeignKey(User,on_delete=models.CASCADE)









class Sleep_record(models.Model):
    USERS=models.ForeignKey(Users,on_delete=models.CASCADE)
    sleep_date=models.CharField(max_length=100)
    bedtime=models.CharField(max_length=100)
    wakeup_time=models.CharField(max_length=100)
    sleep_duration=models.CharField(max_length=100)



class Activity_record(models.Model):
    USERS=models.ForeignKey(Users,on_delete=models.CASCADE)
    activity_date=models.CharField(max_length=100)
    physical_activity=models.CharField(max_length=100)
    screen_time=models.CharField(max_length=100)
    daily_routine=models.CharField(max_length=100)



class sleep_analysis(models.Model):
    USERS=models.ForeignKey(Users,on_delete=models.CASCADE)
    start_date=models.CharField(max_length=100)
    end_date=models.CharField(max_length=100)
    avg_sleep=models.CharField(max_length=100)
    sleep_regularity=models.CharField(max_length=100)
    analysis_result=models.CharField(max_length=100)
    created_at=models.CharField(max_length=100)






class Fatigue_prediction(models.Model):
    USERS=models.ForeignKey(Users,on_delete=models.CASCADE)
    SLEEP_ANALYSIS=models.ForeignKey(sleep_analysis,on_delete=models.CASCADE)
    prediction_date=models.CharField(max_length=100)
    fatigue_score=models.CharField(max_length=100)
    fatigue_level=models.CharField(max_length=100)

    prediction_details=models.TextField()
















class Complaints(models.Model):
    USERS=models.ForeignKey(Users,on_delete=models.CASCADE)
    complaint=models.CharField(max_length=100)
    date=models.CharField(max_length=100)
    reply=models.CharField(max_length=100)
    reply_date=models.CharField(max_length=100)



class Suggestions(models.Model):
    MENTORS=models.ForeignKey(Mentors,on_delete=models.CASCADE)
    USERS=models.ForeignKey(Users,on_delete=models.CASCADE)
    suggestions=models.CharField(max_length=100)
    date=models.CharField(max_length=100)



class Feedback(models.Model):
    MENTORS = models.ForeignKey(Mentors, on_delete=models.CASCADE)
    feedback = models.CharField(max_length=100)
    date = models.CharField(max_length=100)

