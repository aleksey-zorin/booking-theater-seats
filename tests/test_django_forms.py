import pytest
from bookings.forms import BookingForm

@pytest.mark.django_db
def test_form_forbids_occupied_seat(booking, show):
    """Форма не должна позволять занять занятое место."""
    form = BookingForm(data={
        "show": show.pk,
        "row": 5,
        "seat": 5, # Это место уже занято в фикстуре booking
    })
    assert form.is_valid() is False
    # Проверяем, что ошибка именно про занятость (в зависимости от того, как она выводится в форме)
    assert "уже занято" in str(form.errors).lower()

@pytest.mark.django_db
def test_form_allows_free_seat(show):
    """Форма должна разрешать свободное место."""
    form = BookingForm(data={
        "show": show.pk,
        "row": 5,
        "seat": 6,
    })
    assert form.is_valid() is True
