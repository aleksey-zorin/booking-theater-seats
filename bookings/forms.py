"""Формы приложения bookings."""

from django import forms

from plays.models import Play
from users.models import User


class BookingFilterForm(forms.Form):
    """Форма фильтрации списка броней."""

    play = forms.ModelChoiceField(
        queryset=Play.objects.order_by("title"),
        required=False,
        label="Спектакль",
        empty_label="Все спектакли",
    )
    user = forms.ModelChoiceField(
        queryset=User.objects.order_by("name"),
        required=False,
        label="Зритель",
        empty_label="Все зрители",
    )
    sort = forms.ChoiceField(
        required=False,
        label="Сортировка",
        choices=[
            ("date", "По дате"),
            ("play", "По спектаклю"),
            ("user", "По зрителю"),
        ],
    )
