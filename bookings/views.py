"""Веб-страницы броней (ORM)."""

from django.db.models import Count, Q
from django.shortcuts import get_object_or_404, render

from bookings.models import Booking
from plays.models import Play
from .forms import BookingFilterForm
from django.shortcuts import redirect
from .forms import BookingForm


def bookings_list(request):
    """Страница /bookings/ — список активных броней с фильтрацией."""
    form = BookingFilterForm(request.GET or None)

    # 1. Исходная выборка: только активные брони.
    bookings = (
        Booking.objects
        .filter(is_cancelled=False)
        .select_related("user", "show", "show__play")
    )

    # 2. Применяем фильтры только если форма прошла валидацию.
    if form.is_bound and form.is_valid():
        selected_play = form.cleaned_data.get("play")
        selected_user = form.cleaned_data.get("user")
        sort = form.cleaned_data.get("sort") or "date"

        if selected_play:
            bookings = bookings.filter(show__play=selected_play)
        if selected_user:
            bookings = bookings.filter(user=selected_user)

        # 3. Сортировка по разрешённым полям.
        sort_fields = {
            "date": "show__datetime",
            "play": "show__play__title",
            "user": "user__name",
        }
        sort_field = sort_fields.get(sort, "show__datetime")
        bookings = bookings.order_by(sort_field, "id")
    else:
        # Если форма не валидна — показываем все активные брони.
        bookings = bookings.order_by("show__datetime", "id")

    # 4. Ограничение выборки.
    bookings = bookings[:100]

    context = {
        "bookings": bookings,
        "form": form,
    }
    return render(request, "bookings/booking_list.html", context)


def booking_detail(request, booking_id: int):
    """Страница /bookings/<booking_id>/ — карточка брони."""
    booking = get_object_or_404(
        Booking.objects.select_related("user", "show", "show__play"),
        pk=booking_id,
    )
    return render(request, "bookings/booking_detail.html", {"booking": booking})


def statistics_sql(request):
    """Страница /bookings/statistics/ — брони по спектаклям."""
    stats = (
        Play.objects
        .annotate(
            bookings_count=Count(
                "shows__bookings",
                filter=Q(shows__bookings__is_cancelled=False),
            )
        )
        .values("title", "bookings_count")
        .order_by("-bookings_count", "title")
    )
    total_active = Booking.objects.filter(is_cancelled=False).count()
    return render(
        request,
        "bookings/statistics.html",
        {"statistics": stats, "total_active": total_active},
    )

def booking_create(request):
    """Страница создания брони."""
    if request.method == "POST":
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save()
            return redirect("bookings:list")
    else:
        form = BookingForm()

    return render(request, "bookings/booking_form.html", {"form": form})

def booking_update(request, booking_id):
    """Редактирование брони."""
    booking = get_object_or_404(Booking, pk=booking_id)

    if request.method == "POST":
        form = BookingForm(request.POST, instance=booking)
        if form.is_valid():
            form.save()
            return redirect("bookings:list")
    else:
        form = BookingForm(instance=booking)

    return render(
        request,
        "bookings/booking_form.html",
        {"form": form, "object": booking},
    )

from django.views.decorators.http import require_POST


@require_POST
def booking_cancel(request, booking_id):
    """Отмена брони через POST-запрос."""
    booking = get_object_or_404(
        Booking.objects.filter(is_cancelled=False),
        pk=booking_id,
    )
    booking.is_cancelled = True
    booking.save(update_fields=["is_cancelled"])
    return redirect("bookings:list")
