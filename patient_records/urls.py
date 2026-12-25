from django.urls import path
from . import views

app_name = 'patient_records'
urlpatterns = [path('', views.records_home, name='home')]
