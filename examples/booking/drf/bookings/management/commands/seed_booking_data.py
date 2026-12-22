"""Idempotent seed command for the DRF booking backend."""

from __future__ import annotations

from datetime import datetime, timezone

from django.core.management.base import BaseCommand

from bookings.models import Room, Slot


class Command(BaseCommand):
    help = "Seed rooms and fixed 30-minute UTC slots idempotently without deleting existing bookings."

    def handle(self, *args, **options) -> None:
        room_a, _ = Room.objects.get_or_create(id=1, defaults={"name": "A", "display_name": "Room A (North)"})
        room_b, _ = Room.objects.get_or_create(id=2, defaults={"name": "B", "display_name": "Room B (South)"})

        seed_slots = [
            (100, room_a, datetime(2020, 1, 1, 9, 0, tzinfo=timezone.utc), datetime(2020, 1, 1, 9, 30, tzinfo=timezone.utc)),
            (101, room_a, datetime(2030, 1, 2, 9, 0, tzinfo=timezone.utc), datetime(2030, 1, 2, 9, 30, tzinfo=timezone.utc)),
            (102, room_b, datetime(2030, 1, 2, 9, 0, tzinfo=timezone.utc), datetime(2030, 1, 2, 9, 30, tzinfo=timezone.utc)),
            (103, room_a, datetime(2030, 1, 2, 9, 30, tzinfo=timezone.utc), datetime(2030, 1, 2, 10, 0, tzinfo=timezone.utc)),
            (104, room_b, datetime(2030, 1, 2, 9, 30, tzinfo=timezone.utc), datetime(2030, 1, 2, 10, 0, tzinfo=timezone.utc)),
        ]
        for sid, room, starts, ends in seed_slots:
            Slot.objects.get_or_create(id=sid, defaults={"room": room, "starts_at": starts, "ends_at": ends})

        self.stdout.write(self.style.SUCCESS(f"Seeded {Room.objects.count()} rooms and {Slot.objects.count()} slots."))
