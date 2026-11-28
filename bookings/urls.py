"""Маршруты приложения bookings."""

from django.urls import path

from . import views

app_name = "bookings"

urlpatterns = [
    path("", views.BookingListView.as_view(), name="list"),
    path("create/", views.BookingCreateView.as_view(), name="create"),
    path("statistics/", views.statistics_sql, name="statistics"),
    path("<int:pk>/", views.BookingDetailView.as_view(), name="detail"),
    path("<int:pk>/edit/", views.BookingUpdateView.as_view(), name="update"),
    path("<int:booking_id>/cancel/", views.booking_cancel, name="cancel"),
]
