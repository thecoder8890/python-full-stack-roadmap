"""Custom DRF exception normalization to match the shared booking error contract."""

from __future__ import annotations

from rest_framework.exceptions import AuthenticationFailed, NotAuthenticated, ParseError, ValidationError
from rest_framework.response import Response
from rest_framework.views import exception_handler


def contract_exception_handler(exc, context):
    if isinstance(exc, (NotAuthenticated, AuthenticationFailed)):
        return Response(
            {"error": {"code": "unauthorized", "message": "Authentication credentials were not provided or are invalid."}},
            status=401,
        )
    if isinstance(exc, ParseError):
        return Response(
            {"error": {"code": "invalid_json", "message": "Malformed JSON request body."}},
            status=400,
        )
    if isinstance(exc, ValidationError):
        return Response(
            {"error": {"code": "invalid_input", "message": "Request payload failed schema validation."}},
            status=422,
        )
    resp = exception_handler(exc, context)
    if resp is None:
        return Response(
            {"error": {"code": "internal_error", "message": "An unexpected persistence error occurred."}},
            status=500,
        )
    return resp
