"""FastAPI implementation of the shared booking API contract."""

from __future__ import annotations

import json
import os
import secrets
from typing import Any

from fastapi import Depends, FastAPI, Header, HTTPException, Request, Response
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel, ConfigDict, StrictInt

from db import (
    BookingNotFoundError,
    BookingRepository,
    SlotClosedError,
    SlotNotFoundError,
    SlotTakenError,
    default_db_path,
)

DEMO_USERS = {
    "alice": "demo-password",
    "bob": "demo-password",
}


class LoginRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    username: str
    password: str


class CreateBookingRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    slot_id: StrictInt


def error_response(status_code: int, code: str, message: str) -> JSONResponse:
    return JSONResponse(status_code=status_code, content={"error": {"code": code, "message": message}})


def create_app(db_path: str | None = None, app_env: str | None = None, clock_iso: str | None = None) -> FastAPI:
    env = (app_env or os.environ.get("APP_ENV", "local")).lower()
    repo = BookingRepository(db_path or default_db_path(), clock_iso=clock_iso)
    tokens: dict[str, str] = {}

    app = FastAPI(title="Booking API (FastAPI)", version="1.0.0")
    app.state.repo = repo
    app.state.tokens = tokens
    app.state.env = env

    origins_env = os.environ.get("CORS_ALLOW_ORIGINS", "")
    allow_origins = [o.strip() for o in origins_env.split(",") if o.strip()]
    if allow_origins:
        app.add_middleware(
            CORSMiddleware,
            allow_origins=allow_origins,
            allow_credentials=False,
            allow_methods=["GET", "POST", "DELETE", "OPTIONS"],
            allow_headers=["Authorization", "Content-Type"],
        )

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(request: Request, exc: RequestValidationError) -> JSONResponse:
        for err in exc.errors():
            if err.get("type") == "json_invalid":
                return error_response(400, "invalid_json", "Malformed JSON request body.")
        return error_response(422, "invalid_input", "Request payload failed schema validation.")

    @app.exception_handler(HTTPException)
    async def http_exception_handler(request: Request, exc: HTTPException) -> JSONResponse:
        if isinstance(exc.detail, dict) and "code" in exc.detail:
            return error_response(exc.status_code, exc.detail["code"], exc.detail["message"])
        return error_response(exc.status_code, "http_error", str(exc.detail))

    @app.exception_handler(Exception)
    async def unhandled_exception_handler(request: Request, exc: Exception) -> JSONResponse:
        return error_response(500, "internal_error", "An unexpected persistence error occurred.")

    def get_current_user(authorization: str | None = Header(default=None)) -> str:
        if not authorization or not authorization.startswith("Bearer "):
            raise HTTPException(
                status_code=401,
                detail={"code": "unauthorized", "message": "Authentication credentials were not provided or are invalid."},
            )
        token = authorization[len("Bearer ") :].strip()
        user = tokens.get(token)
        if not user:
            raise HTTPException(
                status_code=401,
                detail={"code": "unauthorized", "message": "Authentication credentials were not provided or are invalid."},
            )
        return user

    @app.get("/health")
    def health() -> dict[str, str]:
        return {"status": "ok", "backend": "fastapi"}

    @app.post("/auth/login")
    def login(payload: LoginRequest) -> dict[str, str]:
        if env == "production":
            raise HTTPException(
                status_code=403,
                detail={"code": "demo_disabled", "message": "Demo login is disabled in production mode."},
            )
        expected = DEMO_USERS.get(payload.username)
        if not expected or not secrets.compare_digest(payload.password, expected):
            raise HTTPException(
                status_code=401,
                detail={"code": "unauthorized", "message": "Invalid username or password."},
            )
        token = secrets.token_urlsafe(24)
        tokens[token] = payload.username
        return {"token": token, "username": payload.username}

    @app.post("/auth/logout", status_code=204)
    def logout(authorization: str | None = Header(default=None)) -> Response:
        if authorization and authorization.startswith("Bearer "):
            tokens.pop(authorization[len("Bearer ") :].strip(), None)
        return Response(status_code=204)

    @app.get("/slots")
    def list_slots() -> dict[str, list[dict[str, Any]]]:
        return {"items": repo.list_slots(include_past=False)}

    @app.post("/bookings", status_code=201)
    async def create_booking(request: Request, user: str = Depends(get_current_user)) -> JSONResponse:
        raw_body = await request.body()
        try:
            parsed = json.loads(raw_body.decode("utf-8"))
        except Exception:
            return error_response(400, "invalid_json", "Malformed JSON request body.")
        if not isinstance(parsed, dict):
            return error_response(422, "invalid_input", "Request body must be a JSON object.")
        try:
            body = CreateBookingRequest.model_validate(parsed)
        except Exception:
            return error_response(422, "invalid_input", "Invalid or unexpected fields in request body.")

        try:
            booking = repo.create_booking(user_id=user, slot_id=body.slot_id)
        except SlotNotFoundError:
            return error_response(404, "not_found", "Slot not found.")
        except SlotClosedError:
            return error_response(409, "slot_closed", "This slot is in the past and cannot be booked.")
        except SlotTakenError:
            return error_response(409, "slot_taken", "This slot has already been booked.")
        except Exception:
            return error_response(500, "internal_error", "An unexpected persistence error occurred.")

        return JSONResponse(status_code=201, content=booking)

    @app.get("/bookings")
    def list_bookings(user: str = Depends(get_current_user)) -> dict[str, list[dict[str, Any]]]:
        return {"items": repo.list_user_bookings(user_id=user)}

    @app.delete("/bookings/{booking_id}", status_code=204)
    def delete_booking(booking_id: int, user: str = Depends(get_current_user)) -> Response:
        try:
            repo.cancel_booking(user_id=user, booking_id=booking_id)
        except BookingNotFoundError:
            return error_response(404, "not_found", "Booking not found.")
        return Response(status_code=204)

    @app.post("/_test/reset", status_code=204)
    def test_reset() -> Response:
        if env == "production":
            return error_response(404, "not_found", "Not found.")
        repo.init_and_seed(reset=True)
        tokens.clear()
        return Response(status_code=204)

    return app


app = create_app()
