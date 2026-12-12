from django.urls import reverse

def test_booking_list_requires_login(client):
    """Анонимного пользователя кидает на страницу входа."""
    response = client.get(reverse("bookings:list"))
    assert response.status_code == 302
    assert "/users/login/" in response.url


def test_user_sees_own_bookings(client, user, booking):
    """Пользователь видит свои брони."""
    client.force_login(user)
    response = client.get(reverse("bookings:list"))
    assert response.status_code == 200
    assert booking in response.context["bookings"]


def test_user_cannot_open_another_booking(client, user, another_user, booking):
    """Пользователь не может открыть чужую бронь (должен быть 404)."""
    client.force_login(another_user) # Логинимся под ДРУГИМ пользователем
    # booking принадлежит user, а не another_user
    url = reverse("bookings:detail", kwargs={"pk": booking.pk})
    response = client.get(url)
    assert response.status_code == 404
