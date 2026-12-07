"""Веб-страницы броней (CBV) с разграничением доступа."""

from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Count, Q
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.views.decorators.http import require_POST
from django.views.generic import CreateView, DetailView, ListView, UpdateView

from bookings.forms import BookingFilterForm, BookingForm
from bookings.models import Booking
from plays.models import Play
from theatre.mixins import DataMixin


class BookingListView(DataMixin, LoginRequiredMixin, ListView):
    """Список активных броней текущего пользователя."""

    model = Booking
    template_name = "bookings/booking_list.html"
    context_object_name = "bookings"
    paginate_by = 5
    title_page = "Бронирования"

    def get_queryset(self):
        # Форма фильтрации из GET-параметров.
        self.filter_form = BookingFilterForm(self.request.GET or None)
        self.filter_valid = (
            self.filter_form.is_bound and self.filter_form.is_valid()
        )

        # Базовая выборка: только активные брони ТЕКУЩЕГО пользователя.
        bookings = (
            Booking.objects
            .filter(user=self.request.user, is_cancelled=False)
            .select_related("user", "show", "show__play")
        )

        # Применяем фильтры и сортировку при валидной форме.
        if self.filter_valid:
            selected_play = self.filter_form.cleaned_data.get("play")
            sort = self.filter_form.cleaned_data.get("sort") or "date"

            if selected_play:
                bookings = bookings.filter(show__play=selected_play)

            sort_fields = {
                "date": "show__datetime",
                "play": "show__play__title",
                "user": "user__first_name",
            }
            sort_field = sort_fields.get(sort, "show__datetime")
            bookings = bookings.order_by(sort_field, "id")
        else:
            bookings = bookings.order_by("show__datetime", "id")

        return bookings

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["form"] = self.filter_form
        return context


class BookingDetailView(DataMixin, LoginRequiredMixin, DetailView):
    """Карточка брони (только своя)."""

    model = Booking
    template_name = "bookings/booking_detail.html"
    context_object_name = "booking"
    title_page = "Бронирование"

    def get_queryset(self):
        # Если пользователь запросит чужую бронь — получит 404.
        return (
            Booking.objects
            .filter(user=self.request.user)
            .select_related("user", "show", "show__play")
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return self.get_mixin_context(
            context, title=f"Бронь №{self.object.pk}"
        )


class BookingCreateView(DataMixin, LoginRequiredMixin, CreateView):
    """Создание брони. Владелец назначается автоматически."""

    model = Booking
    form_class = BookingForm
    template_name = "bookings/booking_form.html"
    success_url = reverse_lazy("bookings:list")
    title_page = "Создание брони"

    def form_valid(self, form):
        # Назначаем текущего пользователя владельцем брони.
        form.instance.user = self.request.user
        return super().form_valid(form)


class BookingUpdateView(DataMixin, LoginRequiredMixin, UpdateView):
    """Редактирование брони (только своей)."""

    model = Booking
    form_class = BookingForm
    template_name = "bookings/booking_form.html"
    success_url = reverse_lazy("bookings:list")
    title_page = "Редактирование брони"

    def get_queryset(self):
        return Booking.objects.filter(user=self.request.user)


@require_POST
@login_required
def booking_cancel(request, booking_id):
    """Отмена брони через POST-запрос (только своей)."""
    booking = get_object_or_404(
        Booking.objects.filter(is_cancelled=False, user=request.user),
        pk=booking_id,
    )
    booking.is_cancelled = True
    booking.save(update_fields=["is_cancelled"])
    return redirect("bookings:list")


def statistics_sql(request):
    """Страница /bookings/statistics/ — общая статистика по спектаклям."""
    stats = (
        Play.objects
        .annotate(
            bookings_count=Count(
                "shows__bookings",
                filter=Q(shows__bookings__is_cancelled=False),
            )
        )
        .values("title", "bookings_count", "poster")
        .order_by("-bookings_count", "title")
    )

    total_active = Booking.objects.filter(is_cancelled=False).count()
    has_any = Booking.objects.exists()
    first_play = Play.objects.order_by("title").first()

    return render(
        request,
        "bookings/statistics.html",
        {
            "statistics": stats,
            "total_active": total_active,
            "has_any": has_any,
            "first_play": first_play,
        },
    )
