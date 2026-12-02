from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("detectar/", views.detectar, name="detectar"),
]