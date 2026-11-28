"""Маршруты приложения plays."""

from django.urls import path

from . import views

app_name = "plays"

urlpatterns = [
    path("", views.PlayListView.as_view(), name="list"),
    path("free-seats/", views.free_seats_sql, name="free_seats"),
    path("<int:pk>/", views.PlayDetailView.as_view(), name="detail"),
]
