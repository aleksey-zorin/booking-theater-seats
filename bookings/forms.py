"""Формы приложения bookings."""

from django import forms
from django.core.exceptions import ValidationError

from bookings.models import Booking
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


class BookingForm(forms.ModelForm):
    """Форма создания и редактирования бронирования."""

    class Meta:
        model = Booking
        fields = ["show", "user", "row", "seat"]
        labels = {
            "show": "Показ",
            "user": "Зритель",
            "row": "Ряд",
            "seat": "Место",
        }
        widgets = {
            "show": forms.Select(attrs={"class": "form-select"}),
            "user": forms.Select(attrs={"class": "form-select"}),
            "row": forms.NumberInput(attrs={"class": "form-control", "min": 1}),
            "seat": forms.NumberInput(attrs={"class": "form-control", "min": 1}),
        }

    def clean(self):
        """Проверка бизнес-правил: место в зале и не занято."""
        cleaned_data = super().clean()
        show = cleaned_data.get("show")
        row = cleaned_data.get("row")
        seat = cleaned_data.get("seat")

        # Если хоть одно поле не прошло стандартную валидацию — выходим.
        if show is None or row is None or seat is None:
            return cleaned_data

        # Проверка: ряд и место — положительные числа.
        if row < 1 or seat < 1:
            raise ValidationError(
                "Ряд и место должны быть больше нуля."
            )

        # Проверка: место в пределах зала.
        if row > show.rows or seat > show.seats_per_row:
            raise ValidationError(
                f"В этом зале только {show.rows} рядов "
                f"и {show.seats_per_row} мест в ряду."
            )

        # Проверка: место не занято активной бронью
        # (при редактировании исключаем саму бронь).
        existing = (
            Booking.objects
            .filter(show=show, row=row, seat=seat, is_cancelled=False)
            .exclude(pk=self.instance.pk)
            .exists()
        )
        if existing:
            raise ValidationError(
                "Это место уже занято на выбранном показе."
            )

        return cleaned_data
