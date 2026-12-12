def test_booking_creation(booking):
    """Тест создания брони."""
    assert booking.pk is not None
    assert booking.is_cancelled is False
    assert booking.user.username == "test_user"


def test_booking_cancel(booking):
    """Тест отмены брони."""
    booking.is_cancelled = True
    booking.save()
    booking.refresh_from_db()
    assert booking.is_cancelled is True
