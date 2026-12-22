"""URL configuration for the DRF booking backend."""

from django.urls import path

from bookings.views import (
    BookingDetailView,
    BookingListCreateView,
    HealthView,
    LoginView,
    LogoutView,
    SlotListView,
    TestResetView,
)

urlpatterns = [
    path("health", HealthView.as_view(), name="health"),
    path("auth/login", LoginView.as_view(), name="login"),
    path("auth/logout", LogoutView.as_view(), name="logout"),
    path("slots", SlotListView.as_view(), name="slots"),
    path("bookings", BookingListCreateView.as_view(), name="bookings"),
    path("bookings/<int:booking_id>", BookingDetailView.as_view(), name="booking-detail"),
    path("_test/reset", TestResetView.as_view(), name="test-reset"),
]
