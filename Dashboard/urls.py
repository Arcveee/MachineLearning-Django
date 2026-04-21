from django.contrib import admin
from django.urls import path
from django.urls import include
from . import views
urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('database/', views.database, name='database'),
]
