"""DRF serializers enforcing strict schema validation matching the shared contract."""

from __future__ import annotations

from rest_framework import serializers


class StrictBookingCreateSerializer(serializers.Serializer):
    slot_id = serializers.IntegerField(min_value=1)

    def to_internal_value(self, data):
        if not isinstance(data, dict):
            raise serializers.ValidationError("Request body must be a JSON object.")
        unknown = set(data.keys()) - {"slot_id"}
        if unknown:
            raise serializers.ValidationError(f"Unexpected fields: {sorted(unknown)}")
        raw_slot = data.get("slot_id")
        # Reject booleans and stringified integers for parity with Pydantic StrictInt
        if isinstance(raw_slot, bool) or not isinstance(raw_slot, int):
            raise serializers.ValidationError("slot_id must be an integer.")
        return super().to_internal_value(data)
