import pytest
from django.urls import reverse


@pytest.mark.parametrize("url_name, kwargs, expected_status_anon", [
    ("homepage:index", {}, 200),
    ("plays:list", {}, 200),
    ("bookings:list", {}, 302),  # Редирект на логин
    ("bookings:create", {}, 302),  # Редирект на логин
])
@pytest.mark.django_db
def test_routes_anonymous(client, url_name, kwargs, expected_status_anon):
    """Проверка доступности маршрутов для анонимного пользователя."""
    url = reverse(url_name, kwargs=kwargs)
    response = client.get(url)
    assert response.status_code == expected_status_anon


@pytest.mark.parametrize("url_name, kwargs, expected_status_auth", [
    ("bookings:list", {}, 200),
    ("bookings:create", {}, 200),
    ("users:profile", {}, 200),
])
@pytest.mark.django_db
def test_routes_authenticated(client, user, url_name, kwargs, expected_status_auth):
    """Проверка доступности маршрутов для авторизованного пользователя."""
    client.force_login(user)
    url = reverse(url_name, kwargs=kwargs)
    response = client.get(url)
    assert response.status_code == expected_status_auth
