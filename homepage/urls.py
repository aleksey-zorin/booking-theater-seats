"""Маршруты приложения homepage."""

from django.urls import path

from . import views

app_name = "homepage"

urlpatterns = [
    path("", views.HomeTemplateView.as_view(), name="index"),
]
