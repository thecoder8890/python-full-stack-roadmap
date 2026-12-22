"""DRF views implementing the exact shared booking contract."""

from __future__ import annotations

import os
import secrets

from django.db import IntegrityError, transaction
from django.db.models import Exists, OuterRef
from django.utils import timezone
from rest_framework import status
from rest_framework.exceptions import AuthenticationFailed, NotAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from bookings.models import Booking, Room, Slot
from bookings.serializers import StrictBookingCreateSerializer

DEMO_USERS = {
    "alice": "demo-password",
    "bob": "demo-password",
}
ACTIVE_TOKENS: dict[str, str] = {}


def _is_production() -> bool:
    return os.environ.get("APP_ENV", "local").lower() == "production"


def _require_user(request) -> str:
    auth = request.headers.get("Authorization", "")
    if not auth.startswith("Bearer "):
        raise NotAuthenticated()
    token = auth[len("Bearer ") :].strip()
    user = ACTIVE_TOKENS.get(token)
    if not user:
        raise AuthenticationFailed()
    return user


def _err(status_code: int, code: str, message: str) -> Response:
    return Response({"error": {"code": code, "message": message}}, status=status_code)


class HealthView(APIView):
    def get(self, request):
        return Response({"status": "ok", "backend": "drf"})


class LoginView(APIView):
    def post(self, request):
        if _is_production():
            return _err(403, "demo_disabled", "Demo login is disabled in production mode.")
        username = request.data.get("username") if isinstance(request.data, dict) else None
        password = request.data.get("password") if isinstance(request.data, dict) else None
        expected = DEMO_USERS.get(username or "")
        if not expected or not isinstance(password, str) or not secrets.compare_digest(password, expected):
            return _err(401, "unauthorized", "Invalid username or password.")
        token = secrets.token_urlsafe(24)
        ACTIVE_TOKENS[token] = username
        return Response({"token": token, "username": username})


class LogoutView(APIView):
    def post(self, request):
        auth = request.headers.get("Authorization", "")
        if auth.startswith("Bearer "):
            ACTIVE_TOKENS.pop(auth[len("Bearer ") :].strip(), None)
        return Response(status=status.HTTP_204_NO_CONTENT)


class SlotListView(APIView):
    def get(self, request):
        now = timezone.now()
        active_booking = Booking.objects.filter(slot=OuterRef("pk"), cancelled_at__isnull=True)
        slots = (
            Slot.objects.select_related("room")
            .filter(starts_at__gt=now)
            .annotate(is_taken=Exists(active_booking))
            .order_by("starts_at", "id")
        )
        items = [
            {
                "id": s.id,
                "room": s.room.name,
                "starts_at": s.starts_at.strftime("%Y-%m-%dT%H:%M:%SZ"),
                "available": not s.is_taken,
            }
            for s in slots
        ]
        return Response({"items": items})


class BookingListCreateView(APIView):
    def get(self, request):
        user = _require_user(request)
        bookings = (
            Booking.objects.select_related("slot", "slot__room")
            .filter(user_id=user, cancelled_at__isnull=True)
            .order_by("id")
        )
        items = [
            {
                "id": b.id,
                "slot_id": b.slot_id,
                "room": b.slot.room.name,
                "starts_at": b.slot.starts_at.strftime("%Y-%m-%dT%H:%M:%SZ"),
                "status": "active",
            }
            for b in bookings
        ]
        return Response({"items": items})

    def post(self, request):
        user = _require_user(request)
        serializer = StrictBookingCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        slot_id = serializer.validated_data["slot_id"]

        try:
            with transaction.atomic():
                slot = Slot.objects.filter(pk=slot_id).first()
                if slot is None:
                    return _err(404, "not_found", "Slot not found.")
                if slot.starts_at <= timezone.now():
                    return _err(409, "slot_closed", "This slot is in the past and cannot be booked.")
                booking = Booking.objects.create(user_id=user, slot=slot)
        except IntegrityError as exc:
            msg = str(exc).lower()
            if "unique" in msg or "uq_active_booking_per_slot" in msg:
                return _err(409, "slot_taken", "This slot has already been booked.")
            return _err(500, "internal_error", "An unexpected persistence error occurred.")

        return Response(
            {"id": booking.id, "slot_id": booking.slot_id, "status": "active"},
            status=status.HTTP_201_CREATED,
        )


class BookingDetailView(APIView):
    def delete(self, request, booking_id: int):
        user = _require_user(request)
        with transaction.atomic():
            booking = Booking.objects.filter(pk=booking_id, user_id=user).first()
            if booking is None:
                return _err(404, "not_found", "Booking not found.")
            if booking.cancelled_at is None:
                booking.cancelled_at = timezone.now()
                booking.save(update_fields=["cancelled_at"])
        return Response(status=status.HTTP_204_NO_CONTENT)


class TestResetView(APIView):
    def post(self, request):
        if _is_production():
            return _err(404, "not_found", "Not found.")
        Booking.objects.all().delete()
        ACTIVE_TOKENS.clear()
        return Response(status=status.HTTP_204_NO_CONTENT)
