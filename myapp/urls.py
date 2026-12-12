from django.contrib import admin
from django.conf import settings
from django.conf.urls.static import static
from myapp import views
from django.urls import path

urlpatterns=[
    path('admin/', admin.site.urls),
    path('login1',views.login1),
    path('login_post',views.login_post),
    path('mentors_register',views.mentors_register),
    path('mentors_register_post',views.mentors_register_post),
    path('admin_home',views.admin_home),
    path('',views.index),
    path('logout1',views.logout1),
    path('mentor_home',views.mentor_home),
    path('change_password_admin_post',views.change_password_admin_post),
    path('change_password_admin',views.change_password_admin),
    path('change_password',views.change_password),
    path('change_password_post',views.change_password_post),

    path('forgotpassword',views.forgotpassword),
    path('forgotpasswordbuttonclick',views.forgotpasswordbuttonclick),
    path('otp',views.otp),
    path('otpbuttonclick',views.otpbuttonclick),
    path('forgotpswdpswed',views.forgotpswdpswed),
    path('forgotpswdpswedbuttonclick',views.forgotpswdpswedbuttonclick),
    path('forgotemail', views.forgotemail),
    path('forgotpass', views.forgotpass),
    path('users_view_mentors',views.users_view_mentors),
    path('accept_mentors/<id>',views.accept_mentors),
    path('reject_mentors/<id>',views.reject_mentors),
    path('verified_mentors',views.verified_mentors),
    path('add_complaint',views.add_complaint),
    path('view_complaint',views.view_complaint),
    path('add_reply/<id>',views.add_reply),
    path('user_register',views.user_register),
    path('user_login',views.user_login),
    path('view_feedback',views.view_feedback),
    path('add_feedback',views.add_feedback),
    path('add_feedback_post',views.add_feedback_post),
    path('edit_profile',views.edit_profile),
    path('mentor_profile',views.mentor_profile),
    path('edit_profile_post',views.edit_profile_post),
    path('user_view_profile',views.user_view_profile),
    path('view_sleep_details',views.view_sleep_details),
    path('add_sleep_details',views.add_sleep_details),
    path('add_activity_details',views.add_activity_details),
    path('view_activity_details',views.view_activity_details),
    path('view_users',views.view_users),
    path('view_users_admin',views.view_users_admin),
    path('generate_fatigue_prediction',
     views.generate_fatigue_prediction,
     name='generate_fatigue_prediction'),
     path(
    'view_ai_fatigue_reports',
    views.view_ai_fatigue_reports,
    name='view_ai_fatigue_reports'
),

path(
    'view_sleep_records_mentor',
    views.view_sleep_records_mentor,
    name='view_sleep_records_mentor'
),
path('view_reply',views.view_reply),

path(
    'view_ai_fatigue_reports_mentor',
    views.view_ai_fatigue_reports_mentor,
    name='view_ai_fatigue_reports_mentor'
),
path(
    'admin_ai_prediction_report',
    views.admin_ai_prediction_report,
    name='admin_ai_prediction_report'
),
path('add_suggestion_post',views.add_suggestion_post),
path('add_suggestion/<id>',views.add_suggestion),

path('view_suggestions',views.view_suggestions),
path('view_mentors_admin',views.view_mentors_admin),

path('user_edit_profile_post',views.user_edit_profile_post),
]

urlpatterns+=static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)