"""Playwright UI verification tests for examples/booking/web/ and docs/index.html.

Run with:
    pip install pytest playwright && playwright install chromium
    pytest examples/booking/web/test_ui_playwright.py -v
"""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

import pytest
from playwright.sync_api import Page, Route, expect, sync_playwright

WEB_BASE_URL = os.getenv("WEB_BASE_URL", "http://127.0.0.1:8080").rstrip("/")
DOCS_BASE_URL = os.getenv("DOCS_BASE_URL", "http://127.0.0.1:8090").rstrip("/")
REPO_ROOT = Path(__file__).resolve().parents[3]

INITIAL_SLOTS = [
    {"id": 101, "room": "A", "starts_at": "2030-01-02T09:00:00Z", "available": True},
    {"id": 102, "room": "B", "starts_at": "2030-01-02T09:00:00Z", "available": True},
]


def _json(route: Route, payload: Any, status: int = 200) -> None:
    route.fulfill(status=status, content_type="application/json", body=json.dumps(payload))


@pytest.fixture()
def page() -> Page:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        pg = context.new_page()
        yield pg
        context.close()
        browser.close()


def _install_mocks(page: Page, *, booking_status: int = 201) -> dict[str, list[str]]:
    calls: dict[str, list[str]] = {"slots": [], "bookings": []}
    slots = [dict(s) for s in INITIAL_SLOTS]
    bookings: list[dict[str, Any]] = []

    def handler(route: Route) -> None:
        url = route.request.url
        method = route.request.method
        if method == "GET" and url.endswith("/slots"):
            calls["slots"].append(url)
            _json(route, {"items": slots}, 200)
            return
        if method == "POST" and url.endswith("/auth/login"):
            body = route.request.post_data_json or {}
            user = body.get("username", "alice")
            _json(route, {"token": f"tok-{user}", "username": user}, 200)
            return
        if method == "GET" and url.endswith("/bookings"):
            _json(route, {"items": bookings}, 200)
            return
        if method == "POST" and url.endswith("/bookings"):
            calls["bookings"].append(url)
            body = route.request.post_data_json or {}
            sid = int(body.get("slot_id", 101))
            if booking_status == 201:
                for s in slots:
                    if s["id"] == sid:
                        s["available"] = False
                bookings.append({"id": 501, "slot_id": sid, "room": "A", "starts_at": "2030-01-02T09:00:00Z", "status": "active"})
                _json(route, {"id": 501, "slot_id": sid, "status": "active"}, 201)
                return
            for s in slots:
                if s["id"] == sid:
                    s["available"] = False
            _json(route, {"error": {"code": "slot_taken", "message": "This slot has already been booked."}}, 409)
            return
        route.continue_()

    page.route("**/fastapi/**", handler)
    page.route("**/drf/**", handler)
    return calls


def test_load_signin_and_book_201(page: Page) -> None:
    _install_mocks(page, booking_status=201)
    page.goto(WEB_BASE_URL, wait_until="domcontentloaded")
    expect(page.locator(".slot-item")).to_have_count(2)
    page.locator("#username-select").select_option("alice")
    page.locator("#login-btn").click()
    expect(page.locator("#status-banner")).to_contain_text("Signed in as alice")
    page.locator("input[name='slot'][value='101']").check()
    page.locator("#book-btn").click()
    expect(page.locator("#status-banner")).to_contain_text("Confirmed booking #501")


def test_conflict_409_refreshes_without_silent_switch(page: Page) -> None:
    _install_mocks(page, booking_status=409)
    page.goto(WEB_BASE_URL, wait_until="domcontentloaded")
    page.locator("#login-btn").click()
    page.locator("input[name='slot'][value='101']").check()
    page.locator("#book-btn").click()
    expect(page.locator("#status-banner")).to_contain_text("slot_taken")
    # Slot 102 must NOT be silently auto-selected
    assert not page.locator("input[name='slot'][value='102']").is_checked()
    assert page.locator("#book-btn").is_disabled()


def test_backend_switch_clears_session(page: Page) -> None:
    calls = _install_mocks(page, booking_status=201)
    page.goto(WEB_BASE_URL, wait_until="domcontentloaded")
    page.locator("#login-btn").click()
    page.locator("#backend-select").select_option("/drf")
    expect(page.locator("#bookings-signed-out")).to_be_visible()
    assert any("/drf/slots" in u for u in calls["slots"])


def test_docs_finder_search_and_cost_filter(page: Page) -> None:
    page.goto(f"{DOCS_BASE_URL}/index.html", wait_until="domcontentloaded")
    expect(page.locator(".result-card").first).to_be_visible()
    page.locator("#q").fill("django")
    page.locator("#cost").select_option("free")
    expect(page.locator("#result-count")).to_contain_text("Showing")
