"""Веб-страницы спектаклей и показов (CBV)."""

from django.db.models import Count, Q
from django.shortcuts import render
from django.views.generic import DetailView, ListView

from bookings.models import Booking
from plays.models import Play, Show
from theatre.mixins import DataMixin


class PlayListView(DataMixin, ListView):
    """Список спектаклей."""

    model = Play
    template_name = "plays/play_list.html"
    context_object_name = "plays"
    ordering = "title"
    title_page = "Спектакли"


class PlayDetailView(DataMixin, DetailView):
    """Карточка спектакля с его показами."""

    model = Play
    template_name = "plays/play_detail.html"
    context_object_name = "play"
    title_page = "Спектакль"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Список показов текущего спектакля.
        context["shows"] = self.object.shows.order_by("datetime")
        return context


def free_seats_sql(request):
    """Страница /plays/free-seats/ — занятые места на показе."""
    show_id = request.GET.get("show_id")
    seats = Booking.objects.none()
    error = None
    show = None

    if show_id:
        try:
            show_pk = int(show_id)
        except ValueError:
            error = "Некорректный идентификатор показа."
        else:
            show = Show.objects.filter(pk=show_pk).first()
            if show is None:
                error = "Показ не найден."
            else:
                seats = (
                    Booking.objects
                    .filter(show=show, is_cancelled=False)
                    .order_by("row", "seat")
                )

    context = {
        "show_id": show_id,
        "seats": seats,
        "error": error,
        "show": show,
    }

    if show is not None:
        context["stats"] = (
            Booking.objects
            .filter(show=show)
            .aggregate(
                total=Count("id"),
                active=Count("id", filter=Q(is_cancelled=False)),
                cancelled=Count("id", filter=Q(is_cancelled=True)),
            )
        )

    return render(request, "plays/free_seats.html", context)
