from django.urls import path
from .views import *

urlpatterns = [
    path('generate/<int:id>/', generate_bill, name='generate_bill'),
    path('bills/', view_bills, name='view_bills'),
    path('pay/<int:id>/', pay_bill, name='pay_bill'),
]
