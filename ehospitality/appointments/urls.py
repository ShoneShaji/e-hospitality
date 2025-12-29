from django.urls import path
from .views import *

urlpatterns = [
    path('book/', book_appointment, name='book_appointment'),
    path('my/', my_appointments, name='my_appointments'),
    path('cancel/<int:id>/', cancel_appointment, name='cancel_appointment'),
]