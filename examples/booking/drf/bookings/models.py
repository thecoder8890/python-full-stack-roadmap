"""Django models implementing the shared booking schema and partial unique index."""

from __future__ import annotations

from django.db import models
from django.db.models import Q


class Room(models.Model):
    name = models.CharField(max_length=64, unique=True)
    display_name = models.CharField(max_length=128, blank=True, default="")

    class Meta:
        ordering = ["name"]

    def __str__(self) -> str:
        return self.name


class Slot(models.Model):
    room = models.ForeignKey(Room, on_delete=models.PROTECT, related_name="slots")
    starts_at = models.DateTimeField()
    ends_at = models.DateTimeField()

    class Meta:
        ordering = ["starts_at", "id"]
        constraints = [
            models.UniqueConstraint(fields=["room", "starts_at"], name="uq_room_slot_start"),
            models.CheckConstraint(condition=Q(ends_at__gt=models.F("starts_at")), name="chk_slot_positive_duration"),
        ]


class Booking(models.Model):
    user_id = models.CharField(max_length=64, db_index=True)
    slot = models.ForeignKey(Slot, on_delete=models.PROTECT, related_name="bookings")
    created_at = models.DateTimeField(auto_now_add=True)
    cancelled_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ["id"]
        constraints = [
            # Database-enforced concurrency invariant: one active booking per slot.
            models.UniqueConstraint(
                fields=["slot"],
                condition=Q(cancelled_at__isnull=True),
                name="uq_active_booking_per_slot",
            )
        ]
