from django.urls import path
from . import views

urlpatterns = [
    path('', views.churn_rate, name='churn_rate'),
]