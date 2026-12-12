


from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.hashers import check_password
from django.core.files.storage import FileSystemStorage
from django.core.mail import message, EmailMultiAlternatives
from django.shortcuts import render, redirect
# Create your views here.
from django.views.decorators.cache import never_cache
from datetime import date
from myapp.models import *
def login1(request):
    return render(request,'login.html')

def index(request):
    return render(request,'index.html')





def login_post(request):
    username=request.POST['un']
    password=request.POST['psw']
    data=authenticate(username=username,password=password)
    if data is not None:
        login(request,data)
        if data.is_superuser:
            messages.success(request,"Loginned successfully")
            return redirect('/myapp/admin_home#a')
        elif data.groups.filter(name='Mentors').exists():
            if Mentors.objects.filter(LOGIN=request.user.id,status="Approved").exists():
                request.session['mid']=Mentors.objects.get(LOGIN=request.user.id).id
                messages.success(request,'Successfully Loginned')
                return redirect('/myapp/mentor_home#a')
            else:
                messages.warning(request,"Not approved")
                return redirect('/myapp/login1#a')
        else:
            messages.warning(request,"Enter valid data")
            return redirect('/myapp/login1#a')
    messages.warning(request,"Enter a data")
    return redirect('/myapp/login1#a')


@login_required(login_url=("/myapp/login1"))
@never_cache
def mentor_home(request):
    return render(request,'mentor/mentor_home.html')


@login_required(login_url=("/myapp/login1"))
@never_cache
def admin_home(request):

    if not request.user.is_superuser:
        return HttpResponseForbidden("Admin access required")

    total_users = Users.objects.count()

    total_mentors = Mentors.objects.count()

    total_complaints = Complaints.objects.count()

    total_feedback = Feedback.objects.count()

    total_suggestions = Suggestions.objects.count()

    context = {
        'total_users': total_users,
        'total_mentors': total_mentors,
        'total_complaints': total_complaints,
        'total_feedback': total_feedback,
        'total_suggestions': total_suggestions,
    }

    return render(request, 'admin/admin_home.html', context)




@login_required(login_url=("/myapp/login1"))
@never_cache
def logout1(request):
    logout(request)
    messages.success(request,'Successfully logout')
    return redirect('/myapp/')



@login_required(login_url=("/myapp/login1"))
@never_cache
def view_mentors_admin(request):
    data=Mentors.objects.exclude(status='Approved')
    return render(request,'admin/view_mentor_verify.html',{'data':data})




@login_required(login_url=("/myapp/login1"))
@never_cache
def verified_mentors(request):
    data=Mentors.objects.filter(status='Approved')
    return render(request,'admin/verified_mentor.html',{'data':data})




@login_required(login_url=("/myapp/login1"))
@never_cache
def accept_mentors(request,id):
    Mentors.objects.filter(id=id).update(status="Approved")
    obj=Mentors.objects.get(id=id)
    username = obj.name
    subject = f"Congratulations - {os.path.basename(settings.BASE_DIR)}"
    html_content = f"""
                        <html>
                        <body style="font-family:Arial,sans-serif;">
                            <h2 style="color:#2c7be5;">{os.path.basename(settings.BASE_DIR)}</h2>

                            <p>Hello,{username}</p>

                            <p>Congragulations</p>

                            <p>Your Profile is Approved  </p>

                            <hr>
                            <small>This is an automated email from {os.path.basename(settings.BASE_DIR)}.</small>

                        </body>
                        </html>
                        """

    email_message = EmailMultiAlternatives(
        subject=subject,
        from_email=None,
        to=[obj.email]
    )

    email_message.attach_alternative(html_content, "text/html")
    email_message.send()
    messages.success(request, 'approved successfully')


    return redirect('/myapp/verified_mentors#a')


@login_required(login_url=("/myapp/login1"))
@never_cache
def reject_mentors(request,id):
    Mentors.objects.filter(id=id).update(status="Rejected")
    obj=Mentors.objects.get(id=id)

    username = obj.name
    subject = f"We Are Sorry - {os.path.basename(settings.BASE_DIR)}"
    html_content = f"""
                        <html>
                        <body style="font-family:Arial,sans-serif;">
                            <h2 style="color:#2c7be5;">{os.path.basename(settings.BASE_DIR)}</h2>

                            <p>Hello,{username}</p>

                            

                            <p>Your Profile is Rejected  </p>

                            <hr>
                            <small>This is an automated email from {os.path.basename(settings.BASE_DIR)}.</small>

                        </body>
                        </html>
                        """

    email_message = EmailMultiAlternatives(
        subject=subject,
        from_email=None,
        to=[obj.email]
    )

    email_message.attach_alternative(html_content, "text/html")
    email_message.send()
    messages.success(request, 'Rejected successfully')

    return redirect('/myapp/view_mentors#a')



@login_required(login_url=("/myapp/login1"))
@never_cache
def change_password(request):
    return render(request,'mentor/change_password.html')

@login_required(login_url=("/myapp/login1"))
@never_cache
def change_password_post(request):
    current_password=request.POST['current_password']
    new_password=request.POST['new_password']
    confirm_password=request.POST['confirm_password']
    res=check_password(current_password,request.user.password)
    if res:
        if new_password==confirm_password:
            messages.info(request,'Passwaord is same in new and confirm password')
            return redirect('/myapp/change_password#a')
        else:
            user=request.user
            user.set_password(new_password)
            user.save()
            logout(request)
            messages.success(request,'Password changed successfully')
            return redirect('/myapp/login1#a')
    messages.info(request,'Password Mismatch')
    return redirect('/myapp/login1#a')


@login_required(login_url=("/myapp/login1"))
@never_cache
def change_password_admin(request):
    return render(request, 'admin/change_password.html')


@login_required(login_url=("/myapp/login1"))
@never_cache
def change_password_admin_post(request):
    current_password = request.POST['current_password']
    new_password = request.POST['new_password']
    confirm_password = request.POST['confirm_password']
    res = check_password(current_password, request.user.password)
    if res:
        if new_password == confirm_password:
            messages.info(request, 'Passwaord is same in new and confirm password')
            return redirect('/myapp/change_password_admin#a')
        else:
            user = request.user
            user.set_password(new_password)
            user.save()
            logout(request)
            messages.success(request, 'Password changed successfully')
            return redirect('/myapp/login1#a')
    messages.info(request, 'Password Mismatch')
    return redirect('/myapp/change_password_admin#a')





from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from django.http import HttpResponse, JsonResponse
from django.contrib.auth.hashers import make_password
from django.contrib.auth.models import User, Group
import random
from django.conf import settings
import os


def forgotpassword(request):
    return render(request, "forgotpassword.html")



def forgotpasswordbuttonclick(request):
    email = request.POST['textfield']

    if User.objects.filter(username=email).exists():

        pwd = str(random.randint(1100, 9999))

        request.session['otp'] = pwd
        request.session['email'] = email

        subject = f"Your OTP - {os.path.basename(settings.BASE_DIR)}"

        html_content = f"""
        <html>
        <body style="font-family:Arial,sans-serif;">
            <h2 style="color:#2c7be5;">{os.path.basename(settings.BASE_DIR)}</h2>

            <p>Hello,</p>

            <p>Your OTP is:</p>

            <div style="
                padding:10px;
                border:1px solid #ddd;
                display:inline-block;
                font-size:20px;
                font-weight:bold;
                color:#2c7be5;
                background:#f5f5f5;
            ">
                {pwd}
            </div>

            <p>Please do not share this OTP with anyone.</p>

            <hr>
            <small>This is an automated email from {os.path.basename(settings.BASE_DIR)}.</small>

        </body>
        </html>
        """

        email_message = EmailMultiAlternatives(
            subject=subject,
            body="Your OTP: " + pwd,
            from_email=None,
            to=[email]
        )

        email_message.attach_alternative(html_content, "text/html")
        email_message.send()

        return HttpResponse(
            "<script>window.location='/myapp/otp'</script>"
        )

    else:
        return HttpResponse(
            "<script>alert('Email not found');window.location='/myapp/forgotpassword'</script>"
        )


def otp(request):
    return render(request,"otp.html")



def otpbuttonclick(request):
    otp = request.POST["textfield"]

    if otp == str(request.session['otp']):
        return HttpResponse("<script>window.location='/myapp/forgotpswdpswed'</script>")
    else:
        return HttpResponse("<script>alert('Incorrect OTP');window.location='/myapp/otp'</script>")



def forgotpswdpswed(request):
    return render(request,"forgotpswdpswed.html")



def forgotpswdpswedbuttonclick(request):
    np = request.POST["password"]

    User.objects.filter(
        username=request.session['email']
    ).update(password=make_password(np))

    return HttpResponse(
        "<script>alert('Password changed successfully');window.location='/myapp/'</script>"
    )




def forgotemail(request):
    from django.core.mail import EmailMultiAlternatives
    from django.http import JsonResponse
    from django.contrib.auth.models import User
    from django.conf import settings
    from datetime import datetime
    import random
    import os
    email = request.POST['email']

    data = User.objects.filter(username=email)

    if data.exists():

        otp = str(random.randint(100000,999999))

        # store in session instead of returning to client
        request.session['otp'] = otp
        request.session['email'] = email

        try:

            project_name = os.path.basename(settings.BASE_DIR)

            subject = "🔑 Forgot Password"

            html = f"""
            <!DOCTYPE html>
            <html>
            <body style="font-family:Arial,sans-serif">

                <div style="
                background:#2c7be5;
                padding:20px;
                text-align:center;
                color:white">

                    <h1>{project_name}</h1>

                </div>

                <div style="padding:25px">

                    <h2>Password Reset Request</h2>

                    <p>Hello,</p>

                    <p>Use the OTP below:</p>

                    <div style="
                    text-align:center;
                    font-size:30px;
                    font-weight:bold;
                    letter-spacing:8px;
                    color:#2c7be5;
                    border:1px dashed #ccc;
                    padding:15px">

                        {otp}

                    </div>

                    <p>Valid for 10 minutes</p>

                    <p>
                    Never share this OTP with anyone.
                    </p>

                    <hr>

                    <small>
                    © {datetime.now().year}
                    {project_name}
                    </small>

                </div>

            </body>
            </html>
            """

            email_message = EmailMultiAlternatives(
                subject=subject,
                body=f"Your OTP: {otp}",
                to=[email]
            )

            email_message.attach_alternative(
                html,
                "text/html"
            )

            email_message.send()

            return JsonResponse({
                'status':'ok', 'otpp':otp
            })

        except Exception as e:

            print(e)

            return JsonResponse({
                'status':'mail failed'
            })

    return JsonResponse({
        'status':'not found'
    })



def forgotpass(request):
    email = request.POST['email']
    npass = request.POST['password']
    cpass = request.POST['confirmpassword']
    print(email,npass,cpass)
    if npass == cpass:
        User.objects.filter(username=email).update(password = make_password(npass))
        return JsonResponse({'status': 'ok'})
    return JsonResponse({'status':'invalid'})


def mentors_register(request):
    return render(request,'mentor/register.html')


def mentors_register_post(request):
    name=request.POST['name']
    email=request.POST['email']
    password=request.POST['password']
    confirm_password=request.POST['confirmPassword']
    place=request.POST['place']
    phone=request.POST['phone']
    post=request.POST['post']
    pin=request.POST['pin']
    lat=request.POST['latitude']
    long=request.POST['longitude']
    photo=request.FILES['proof']
    fs=FileSystemStorage()
    photo_path=fs.url(fs.save(photo.name,photo))
    if User.objects.filter(username=email).exists():
        messages.warning(request,'Email Already Exists')
        return redirect('/myapp/mentors_register#a')
    elif Mentors.objects.filter(phone=phone).exists():
        messages.warning(request,'Phone already Exists')
        return redirect('/myapp/mentors_register#a')
    if password==confirm_password:
        o=User()
        o.username=email
        o.password=make_password(password)
        o.save()
        if Group.objects.filter(name='Mentors').exists():
            o.groups.add(Group.objects.get(name='Mentors'))
        else:
            ob=Group()
            ob.name="Mentors"
            ob.save()
            o.groups.add(Group.objects.get(name='Mentors'))
        obj=Mentors()
        obj.name=name
        obj.email=email
        obj.phone=phone
        obj.place=place
        obj.post=post
        obj.pin=pin
        obj.latitude=lat
        obj.longitude=long
        obj.photo=photo_path
        obj.status="Pending"
        obj.LOGIN_id=o.id
        obj.save()
        messages.success(request,'Successfully registered')
        return redirect('/myapp/login1#a')
    messages.alert(request,'Password Mismatch')
    return redirect('/myapp/mentor_register#a')


def add_complaint(request):
    uid=request.POST['uid']
    complaint=request.POST['complaint']
    obj=Complaints()
    obj.USERS_id=uid
    obj.complaint=complaint
    obj.date=date.today()
    obj.reply="Pending"
    obj.save()
    return JsonResponse({"status":"ok"})



@login_required(login_url='/myapp/login1')
@never_cache
def view_complaint(request):
    data=Complaints.objects.all()
    return render(request,'admin/view_complaints.html',{"data":data})


@login_required(login_url='/myapp/login1')
@never_cache
def add_reply(request,id):
    reply=request.POST['reply']
    Complaints.objects.filter(id=id).update(reply=reply,reply_date=date.today())
    return redirect('/myapp/view_complaint#a')










def user_register(request):
    name=request.POST['name']
    email=request.POST['email']
    password=request.POST['password']
    confirm_password=request.POST['confirmPassword']
    place=request.POST['place']
    phone=request.POST['phone']
    post=request.POST['post']
    pin=request.POST['pin']
    lat=request.POST['latitude']
    long=request.POST['longitude']
    photo=request.FILES['file']
    fs=FileSystemStorage()
    photo_path=fs.url(fs.save(photo.name,photo))
    if User.objects.filter(username=email).exists():
        return JsonResponse({"status":"Email Already Exists"})
    elif Users.objects.filter(phone=phone).exists():
        return JsonResponse({"status":"Phone already Exists"})
    if password==confirm_password:
        o=User()
        o.username=email
        o.password=make_password(password)
        o.save()
        if Group.objects.filter(name='users').exists():
            o.groups.add(Group.objects.get(name='users'))
        else:
            ob=Group()
            ob.name="users"
            ob.save()
            o.groups.add(Group.objects.get(name='users'))
        obj=Users()
        obj.name=name
        obj.email=email
        obj.phone=phone
        obj.place=place
        obj.post=post
        obj.pin=pin
        obj.latitude=lat
        obj.longitude=long
        obj.photo=photo_path
        obj.LOGIN_id=o.id
        obj.save()
        return JsonResponse({'status':"Successfully added"})
    return JsonResponse({"status":"Password Mismatch"})


def user_login(request):
    username=request.POST['username']
    password=request.POST['password']
    data=authenticate(username=username,password=password)
    if data is not None:
        login(request,data)
        if data.groups.filter(name='users').exists():
            if Users.objects.filter(LOGIN=request.user.id).exists():

                uid=Users.objects.get(LOGIN=request.user.id).id
                return JsonResponse({"status":"ok",'uid':str(uid)})
            else:
                return JsonResponse({"status":"doesnot exists"})
        return JsonResponse({"status":"Enter Valid data"})
    return JsonResponse({"status":"Enter data"})


@login_required(login_url='/myapp/login1')
@never_cache
def add_feedback(request):
    return render(request,'mentor/add_feedback.html')







@login_required(login_url='/myapp/login1')
@never_cache
def add_feedback_post(request):
    feedback=request.POST['description']
    obj=Feedback()
    obj.MENTORS_id=request.session['mid']
    obj.feedback=feedback
    obj.date=date.today()
    obj.save()
    messages.success(request,'Feedback added successfully')
    return render(request,'mentor/add_feedback.html')




@login_required(login_url='/myapp/login1')
@never_cache
def add_suggestion(request,id):
    return render(request,'mentor/add_suggestion.html',{'id':id})







@login_required(login_url='/myapp/login1')
@never_cache
def add_suggestion_post(request):
    feedback=request.POST['description']
    id=request.POST['id']
    obj=Suggestions()
    obj.USERS_id=id
    obj.MENTORS_id=request.session['mid']
    obj.suggestions=feedback
    obj.date=date.today()
    obj.save()
    messages.success(request,'Suggestion added successfully')
    return render(request,'mentor/add_feedback.html')


@login_required(login_url='/myapp/login1')
@never_cache
def view_feedback(request):
    data=Feedback.objects.all()
    return render(request,'admin/view_feedback.html',{"data":data})



@login_required(login_url='/myapp/login1')
@never_cache
def mentor_profile(request):
    data=Mentors.objects.get(id=request.session['mid'])
    return render(request,'mentor/manage_profile.html',{"data":data})




@login_required(login_url='/myapp/login1')
@never_cache
def edit_profile(request):
    data=Mentors.objects.get(id=request.session['mid'])
    return render(request,'mentor/edit_profile.html',{"data":data})

@login_required(login_url='/myapp/login1')
@never_cache
def edit_profile_post(request):
    name = request.POST['name']
    email = request.POST['email']

    place = request.POST['place']
    phone = request.POST['phone']
    post = request.POST['post']
    pin = request.POST['pin']
    lat = request.POST['latitude']
    long = request.POST['longitude']
    obj=Mentors.objects.get(id=request.session['mid'])
    changed=(
        obj.name!=name
        or obj.email!=email
        or obj.phone!=phone
        or obj.place!=place
        or obj.post!=post
        or obj.pin!=pin
        or obj.latitude!=lat
        or obj.longitude!=long

    )
    if 'photo' in request.FILES:
        photo=request.POST['photo']
        fs=FileSystemStorage()
        photo_path=fs.url(fs.save(photo.name,photo))
        Mentors.objects.filter(id=request.session['mid']).update(photo=photo_path)
        changed=True

    if changed:
        Mentors.objects.filter(id=request.session['mid']).update(name=name,email=email,phone=phone,place=place,post=post,pin=pin,lat=lat,long=long)
        messages.success(request,'Profile Updated Successfully')
        return redirect('/myapp/mentor_profile#a')
    messages.warning(request,'No Updations have done')
    return redirect('/myapp/mentor_profile#a')



def user_view_profile(request):
    ar=[]
    uid=request.POST['uid']
    data=Users.objects.filter(id=uid)
    for i in data:
        ar.append({
            'id':i.id,
            'name':i.name,
            'email':i.email,
            'phone':i.phone,
            'place':i.place,
            'post':i.post,
            'pin':i.pin,
            'lat':i.latitude,
            'long':i.longitude,
            'photo':i.photo,


        })
    return JsonResponse({"status":"ok","message":ar})


def add_sleep_details(request):
    sleep_date=request.POST['sleep_date']
    bedtime=request.POST['bedtime']
    sleep_duration=request.POST['sleep_duration']
    wakeup_time=request.POST['wakeup_time']
    uid=request.POST['uid']
    obj=Sleep_record()
    obj.USERS_id=uid
    obj.sleep_date=sleep_date
    obj.sleep_duration=sleep_duration
    obj.wakeup_time=wakeup_time
    obj.bedtime=bedtime
    obj.save()
    return JsonResponse({"status":"ok"})



def view_sleep_details(request):
    ar=[]
    uid=request.POST['uid']
    data=Sleep_record.objects.filter(USERS_id=uid)
    for i in data:
        ar.append({
            'id':i.id,
            'sleep_date':i.sleep_date,
            'bedtime':i.bedtime,
            'sleep_duration':i.sleep_duration,
            'wakeup_time':i.wakeup_time,

        })
    return JsonResponse({"status":"ok",'message':ar})




def add_activity_details(request):

    activity_date = request.POST['activity_date']
    physical_activity = request.POST['physical_activity']
    screen_time = request.POST['screen_time']
    daily_routine = request.POST['daily_routine']

    uid = request.POST['uid']

    obj = Activity_record()

    obj.USERS_id = uid
    obj.activity_date = activity_date
    obj.physical_activity = physical_activity
    obj.screen_time = screen_time
    obj.daily_routine = daily_routine

    obj.save()

    return JsonResponse({"status": "ok"})


def view_activity_details(request):

    ar = []

    uid = request.POST['uid']

    data = Activity_record.objects.filter(USERS_id=uid)

    for i in data:

        ar.append({
            'id': i.id,
            'activity_date': i.activity_date,
            'physical_activity': i.physical_activity,
            'screen_time': i.screen_time,
            'daily_routine': i.daily_routine
        })

    return JsonResponse({
        "status": "ok",
        "message": ar
    })

@login_required(login_url='/myapp/login1')
@never_cache
def view_users_admin(request):
    data=Users.objects.all()
    return render(request,'admin/view_users.html',{'data':data})


@login_required(login_url='/myapp/login1')
@never_cache
def view_users(request):
    data=Users.objects.all()
    return render(request,'mentor/view_users.html',{'data':data})





from datetime import datetime
from django.http import JsonResponse
from django.utils import timezone

from myapp.ai_engine.predict_fatigue import predict_daytime_sleepiness




def generate_fatigue_prediction(request):

    uid = request.POST.get('uid')

    if not uid:
        return JsonResponse({
            'status': 'error',
            'message': 'User ID missing'
        })

    # Get user's sleep records
    sleep_records = Sleep_record.objects.filter(
        USERS_id=uid
    ).order_by('-sleep_date')[:30]

    sleep_by_date = {}

    for i in sleep_records:

        try:
            sleep_date = datetime.strptime(
                i.sleep_date, '%Y-%m-%d'
            ).date()

            duration = float(i.sleep_duration)

            if 0 < duration <= 24:

                if sleep_date not in sleep_by_date:
                    sleep_by_date[sleep_date] = []

                sleep_by_date[sleep_date].append(duration)

        except (ValueError, TypeError):
            continue

    if len(sleep_by_date) < 7:

        return JsonResponse({
            'status': 'insufficient_data',
            'message': 'Please enter at least 7 days of sleep records.'
        })

    # Separate weekday and weekend sleep
    weekday_sleep = []
    weekend_sleep = []

    for d, values in sleep_by_date.items():

        daily_average = sum(values) / len(values)

        if d.weekday() < 5:
            weekday_sleep.append(daily_average)
        else:
            weekend_sleep.append(daily_average)

    if not weekday_sleep or not weekend_sleep:

        return JsonResponse({
            'status': 'insufficient_data',
            'message': 'Sleep records must include weekdays and weekends.'
        })

    weekday_avg = sum(weekday_sleep) / len(weekday_sleep)

    weekend_avg = sum(weekend_sleep) / len(weekend_sleep)

    avg_sleep = (
        (weekday_avg * 5) + (weekend_avg * 2)
    ) / 7

    weekend_difference = weekend_avg - weekday_avg

    # Get matching activity records
    activity_records = Activity_record.objects.filter(
        USERS_id=uid
    )

    activity_by_date = {}

    for i in activity_records:

        try:

            activity_date = datetime.strptime(
                i.activity_date, '%Y-%m-%d'
            ).date()

            if activity_date not in sleep_by_date:
                continue

            screen_time = float(i.screen_time)

            if not 0 <= screen_time <= 24:
                continue

            if activity_date not in activity_by_date:

                activity_by_date[activity_date] = {
                    'screen': [],
                    'physical': [],
                    'routine': []
                }

            activity_by_date[activity_date]['screen'].append(
                screen_time
            )

            try:
                physical_activity = float(i.physical_activity)

                if 0 <= physical_activity <= 24:

                    activity_by_date[activity_date]['physical'].append(
                        physical_activity
                    )

            except (ValueError, TypeError):
                pass

            activity_by_date[activity_date]['routine'].append(
                str(i.daily_routine).strip().lower()
            )

        except (ValueError, TypeError):
            continue

    if len(activity_by_date) < 5:

        return JsonResponse({
            'status': 'insufficient_data',
            'message': 'Please enter activity records for at least 5 matching days.'
        })

    # Calculate daily average screen time
    daily_screen_times = [
        sum(values['screen']) / len(values['screen'])
        for values in activity_by_date.values()
    ]

    avg_screen_time = (
        sum(daily_screen_times) / len(daily_screen_times)
    )

    # Calculate physical activity average
    daily_physical_times = [
        sum(values['physical']) / len(values['physical'])
        for values in activity_by_date.values()
        if values['physical']
    ]

    if daily_physical_times:

        avg_physical_activity = (
            sum(daily_physical_times) / len(daily_physical_times)
        )

    else:
        avg_physical_activity = None

    # Find the majority daily routine
    routines = []

    for values in activity_by_date.values():
        routines.extend(values['routine'])

    irregular_count = sum(
        1 for r in routines if r == 'irregular'
    )

    regular_count = sum(
        1 for r in routines if r == 'regular'
    )

    if irregular_count > regular_count:
        daily_routine = 'Irregular'
    else:
        daily_routine = 'Regular'

    # Generate AI prediction
    result = predict_daytime_sleepiness(
        avg_sleep_hours=avg_sleep,
        weekend_sleep_difference=weekend_difference,
        screen_time_hours=avg_screen_time
    )

    # Generate personalized recommendations
    recommendation_data = generate_recommendations(

        avg_sleep_hours=avg_sleep,

        screen_time_hours=avg_screen_time,

        weekend_sleep_difference=weekend_difference,

        physical_activity_hours=avg_physical_activity,

        daily_routine=daily_routine,

        daytime_sleepiness_prediction=result['prediction']

    )

    # Save sleep analysis
    start_date = min(sleep_by_date.keys())
    end_date = max(sleep_by_date.keys())

    analysis = sleep_analysis.objects.create(

        USERS_id=uid,

        start_date=str(start_date),

        end_date=str(end_date),

        avg_sleep=str(round(avg_sleep, 2)),

        sleep_regularity=str(round(abs(weekend_difference), 2)),

        analysis_result=result['result'],

        created_at=str(timezone.localdate())

    )

    # Prepare recommendation details
    prediction_details = {

        'attention_level': recommendation_data['attention_level'],

        'recommendations': recommendation_data['recommendations'],

        'avg_sleep': round(avg_sleep, 2),

        'screen_time': round(avg_screen_time, 2),

        'physical_activity': (
            round(avg_physical_activity, 2)
            if avg_physical_activity is not None
            else None
        ),

        'daily_routine': daily_routine,

        'weekend_difference': round(weekend_difference, 2)

    }

    # Save AI prediction and recommendations
    Fatigue_prediction.objects.create(

        USERS_id=uid,

        SLEEP_ANALYSIS=analysis,

        prediction_date=str(timezone.localdate()),

        fatigue_score=str(result['probability']),

        fatigue_level=result['result'],

        prediction_details=json.dumps(
            prediction_details,
            ensure_ascii=False
        )

    )

    return JsonResponse({

        'status': 'ok',

        'result': result['result'],

        'prediction': result['prediction'],

        'probability': result['probability'],

        'attention_level': recommendation_data['attention_level'],

        'recommendations': recommendation_data['recommendations'],

        'avg_sleep': round(avg_sleep, 2),

        'screen_time': round(avg_screen_time, 2),

        'physical_activity': (
            round(avg_physical_activity, 2)
            if avg_physical_activity is not None
            else None
        )

    })



import json

from myapp.ai_engine.recommendations import generate_recommendations

def view_ai_fatigue_reports(request):

    uid = request.POST.get('uid')

    if not uid:
        return JsonResponse({
            'status': 'error',
            'message': 'User ID is missing'
        })

    data = Fatigue_prediction.objects.filter(
        USERS_id=uid
    ).select_related(
        'SLEEP_ANALYSIS'
    ).order_by(
        '-prediction_date', '-id'
    )

    ar = []

    for i in data:

        try:
            details = json.loads(i.prediction_details)

            if not isinstance(details, dict):
                details = {}

        except (json.JSONDecodeError, TypeError):
            details = {}

        ar.append({

            'id': i.id,

            'prediction_date': i.prediction_date,

            'fatigue_score': i.fatigue_score,

            'fatigue_level': i.fatigue_level,

            'attention_level': details.get(
                'attention_level', 'Not available'
            ),

            'recommendations': details.get(
                'recommendations', []
            ),

            'physical_activity': details.get(
                'physical_activity'
            ),

            'daily_routine': details.get(
                'daily_routine'
            ),

            'screen_time': details.get(
                'screen_time'
            ),

            'start_date': i.SLEEP_ANALYSIS.start_date,

            'end_date': i.SLEEP_ANALYSIS.end_date,

            'avg_sleep': i.SLEEP_ANALYSIS.avg_sleep,

            'sleep_regularity': i.SLEEP_ANALYSIS.sleep_regularity,

            'analysis_result': i.SLEEP_ANALYSIS.analysis_result

        })

    return JsonResponse({
        'status': 'ok',
        'message': ar
    })
import json
import ast

from django.http import HttpResponseForbidden


@login_required(login_url='/myapp/login1')
@never_cache
def view_sleep_records_mentor(request):

    if not request.user.groups.filter(name='Mentors').exists():
        return HttpResponseForbidden("Mentor access required")

    if not Mentors.objects.filter(
        LOGIN=request.user,
        status='Approved'
    ).exists():
        return HttpResponseForbidden("Approved mentor access required")

    sleep_records = Sleep_record.objects.select_related(
        'USERS'
    ).order_by('USERS__name', '-sleep_date')

    activity_records = Activity_record.objects.select_related(
        'USERS'
    ).order_by('USERS__name', '-activity_date')

    return render(
        request,
        'mentor/view_sleep_records.html',
        {
            'sleep_records': sleep_records,
            'activity_records': activity_records
        }
    )

@login_required(login_url='/myapp/login1')
@never_cache
def view_ai_fatigue_reports_mentor(request):

    # Only approved mentors can access this page
    if not request.user.groups.filter(name='Mentors').exists():

        return HttpResponseForbidden("Mentor access required")

    if not Mentors.objects.filter(
        LOGIN=request.user,
        status='Approved'
    ).exists():

        return HttpResponseForbidden("Approved mentor access required")

    # Get all users' AI predictions
    data = Fatigue_prediction.objects.select_related(
        'USERS',
        'SLEEP_ANALYSIS'
    ).order_by('-prediction_date', '-id')

    reports = []

    for i in data:

        details = {}

        # Read saved JSON recommendations
        try:
            details = json.loads(i.prediction_details or '{}')

        except (ValueError, TypeError):

            # Read older records saved using Python dictionary format
            try:
                details = ast.literal_eval(i.prediction_details)

            except (ValueError, SyntaxError, TypeError):
                details = {}

        if not isinstance(details, dict):
            details = {}

        recommendations = details.get('recommendations', [])

        if not isinstance(recommendations, list):
            recommendations = []

        reports.append({

            'prediction': i,

            'attention_level': details.get(
                'attention_level',
                'Not available'
            ),

            'recommendations': recommendations,

            'screen_time': details.get(
                'screen_time',
                'Not available'
            ),

            'physical_activity': details.get(
                'physical_activity',
                'Not available'
            ),

            'daily_routine': details.get(
                'daily_routine',
                'Not available'
            )

        })

    return render(
        request,
        'mentor/view_ai_fatigue_reports.html',
        {'reports': reports}
    )




@login_required(login_url='/myapp/login1')
@never_cache
def admin_ai_prediction_report(request):

    # Only admin can view all users' reports
    if not request.user.is_superuser:
        return HttpResponseForbidden("Admin access required")

    # Get all AI prediction records
    data = Fatigue_prediction.objects.select_related(
        'USERS',
        'SLEEP_ANALYSIS'
    ).order_by('-prediction_date', '-id')

    reports = []

    for i in data:

        details = {}

        try:
            details = json.loads(i.prediction_details or '{}')

        except (ValueError, TypeError):

            try:
                details = ast.literal_eval(i.prediction_details)

            except (ValueError, SyntaxError, TypeError):
                details = {}

        if not isinstance(details, dict):
            details = {}

        reports.append({

            'user_name': i.USERS.name,

            'email': i.USERS.email,

            'phone': i.USERS.phone,

            'prediction_date': i.prediction_date,

            'fatigue_level': i.fatigue_level,

            'fatigue_score': i.fatigue_score,

            'avg_sleep': i.SLEEP_ANALYSIS.avg_sleep,

            'attention_level': details.get(
                'attention_level',
                'Not available'
            )

        })

    return render(
        request,
        'admin/admin_ai_prediction_report.html',
        {'reports': reports}
    )



def view_reply(request):
    ar=[]
    uid=request.POST['uid']
    data=Complaints.objects.filter(USERS_id=uid)
    for i in data:
        ar.append({
            'id':i.id,
            'complaint':i.complaint,
            'complaint_date':i.date,
            'reply':i.reply,
            'reply_date':i.reply_date,
        })
    return JsonResponse({"status":"ok",'message':ar})


def view_suggestions(request):
    uid=request.POST['uid']
    ar=[]
    data=Suggestions.objects.filter(USERS_id=uid)
    for i in data:
        ar.append({
            'id':i.id,
            'suggestions':i.suggestions,
            'date':i.date,
            'mentor_name':i.MENTORS.name,
            'mentor_email':i.MENTORS.email,

        })
    return JsonResponse({"status":"ok",'message':ar})


def users_view_mentors(request):
    data=Mentors.objects.filter(status='Approved')
    ar=[]
    for i in data:
        ar.append({
            'id': i.id,
            'name': i.name,
            'email': i.email,
            'phone': i.phone,
            'place': i.place,
            'post': i.post,
            'pin': i.pin,
            'lat': i.latitude,
            'long': i.longitude,
            'photo': i.photo,

        })
    return JsonResponse({"status":'ok','message':ar})


def user_edit_profile_post(request):
    name = request.POST['name']
    email = request.POST['email']
    uid=request.POST['uid']
    place = request.POST['place']
    phone = request.POST['phone']
    post = request.POST['post']
    pin = request.POST['pin']
    lat = request.POST['lat']
    long = request.POST['long']
    obj = Users.objects.get(id=uid)
    changed = (
        obj.name != name
        or obj.email != email
        or obj.phone != phone
        or obj.place != place
        or obj.post != post
        or obj.pin != pin
        or obj.latitude != lat
        or obj.longitude != long

    )
    if 'photo' in request.FILES:
        photo = request.POST['photo']
        fs = FileSystemStorage()
        photo_path = fs.url(fs.save(photo.name, photo))
        Users.objects.filter(id=request.session['mid']).update(photo=photo_path)
        changed = True

    if changed:
        Users.objects.filter(id=uid).update(name=name, email=email, phone=phone, place=place,
                                                                 post=post, pin=pin, latitude=lat, lomgitude=long)
        return JsonResponse({"status":"ok",'message':'Profile updated successfully'})
    return JsonResponse({"status":'ok','message':'No Updations have done'})




