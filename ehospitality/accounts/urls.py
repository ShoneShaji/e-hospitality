from django.urls import path
from .views import *

urlpatterns = [
    path('register/', register, name='register'),
    path('', login_view, name='login'),
    path('forgot-password/', forgot_password, name='forgot_password'),
    path('logout/', logout_view, name='logout'),
    path('admin-dashboard/', admin_dashboard, name='admin_dashboard'),
    path('admin-users/', admin_users, name='admin_users'),
    path('admin-appointments/', admin_appointments, name='admin_appointments'),
    path('admin-facility/', admin_facility, name='admin_facility'),
]
