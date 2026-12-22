#!/usr/bin/env python3
"""Reproducible standard-library HTTP benchmark for /drf or /fastapi booking backends.

Runs a warm-up, then repeated trials separating read-only GET /slots from
contested POST /bookings (authenticating via POST /auth/login and resetting
state via POST /_test/reset between contested trials).
"""

from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
import json
import os
import platform
import statistics
import sys
import time
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


def _percentile(values: list[float], pct: float) -> float:
    if not values:
        return 0.0
    ordered = sorted(values)
    idx = max(0, min(len(ordered) - 1, int(round((pct / 100.0) * (len(ordered) - 1)))))
    return ordered[idx]


def _http_request(
    url: str,
    method: str = "GET",
    payload: dict[str, Any] | None = None,
    token: str | None = None,
    timeout: float = 10.0,
) -> tuple[int | None, float, str | None, bytes]:
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    headers = {"Accept": "application/json"}
    if data is not None:
        headers["Content-Type"] = "application/json"
    if token:
        headers["Authorization"] = f"Bearer {token}"

    req = Request(url, data=data, headers=headers, method=method)
    start = time.perf_counter()
    try:
        with urlopen(req, timeout=timeout) as resp:
            body = resp.read()
            return resp.status, (time.perf_counter() - start) * 1000.0, None, body
    except HTTPError as exc:
        try:
            body = exc.read()
        except OSError:
            body = b""
        return exc.code, (time.perf_counter() - start) * 1000.0, None, body
    except (URLError, TimeoutError, OSError) as exc:
        return None, (time.perf_counter() - start) * 1000.0, f"{type(exc).__name__}: {exc}", b""


def _reset_and_login(base_url: str, timeout: float) -> str:
    status, _, err, _ = _http_request(f"{base_url}/_test/reset", method="POST", timeout=timeout)
    if err or status != 204:
        raise RuntimeError(f"Reset failed (status={status}, err={err})")
    status, _, err, body = _http_request(
        f"{base_url}/auth/login",
        method="POST",
        payload={"username": "alice", "password": "demo-password"},
        timeout=timeout,
    )
    if err or status != 200:
        raise RuntimeError(f"Login failed (status={status}, err={err})")
    return json.loads(body.decode("utf-8"))["token"]


def _run_batch(
    url: str,
    method: str,
    requests_count: int,
    concurrency: int,
    timeout: float,
    payload: dict[str, Any] | None = None,
    token: str | None = None,
) -> dict[str, Any]:
    latencies: list[float] = []
    counts = {"200": 0, "201": 0, "409": 0, "unexpected": 0}
    with ThreadPoolExecutor(max_workers=concurrency) as pool:
        futures = [
            pool.submit(_http_request, url, method, payload, token, timeout)
            for _ in range(requests_count)
        ]
        for fut in as_completed(futures):
            status, latency_ms, _, _ = fut.result()
            latencies.append(latency_ms)
            key = str(status) if status in {200, 201, 409} else "unexpected"
            counts[key] += 1
    return {
        "requests": requests_count,
        "median_ms": round(statistics.median(latencies), 2) if latencies else 0.0,
        "p95_ms": round(_percentile(latencies, 95.0), 2) if latencies else 0.0,
        "counts": counts,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Reproducible stdlib HTTP benchmark for booking backends.")
    parser.add_argument("--base-url", required=True)
    parser.add_argument("--backend-name", required=True)
    parser.add_argument("--requests", type=int, default=50)
    parser.add_argument("--concurrency", type=int, default=5)
    parser.add_argument("--trials", type=int, default=3)
    parser.add_argument("--warmup", type=int, default=5)
    parser.add_argument("--slot-id", type=int, default=101)
    parser.add_argument("--timeout", type=float, default=10.0)
    parser.add_argument("--json-out")
    args = parser.parse_args(argv)

    base = args.base_url.rstrip("/")
    if args.warmup > 0:
        _run_batch(f"{base}/slots", "GET", args.warmup, min(args.concurrency, args.warmup), args.timeout)

    read_trials = [
        _run_batch(f"{base}/slots", "GET", args.requests, args.concurrency, args.timeout)
        for _ in range(args.trials)
    ]
    write_trials = []
    for _ in range(args.trials):
        token = _reset_and_login(base, args.timeout)
        write_trials.append(
            _run_batch(
                f"{base}/bookings",
                "POST",
                args.requests,
                args.concurrency,
                args.timeout,
                payload={"slot_id": args.slot_id},
                token=token,
            )
        )

    env = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "os": platform.platform(),
        "machine": platform.machine() or "unknown",
        "cpu_count": os.cpu_count(),
        "python": f"{platform.python_implementation()} {platform.python_version()}",
    }
    report = {
        "backend_name": args.backend_name,
        "base_url": base,
        "environment": env,
        "results": {"get_slots": read_trials, "post_bookings_contested": write_trials},
    }

    print(f"### Benchmark: `{args.backend_name}` ({env['os']}, {env['cpu_count']} CPUs, {env['python']})\n")
    print("| Scenario | Trial | Requests | Median (ms) | p95 (ms) | 200 | 201 | 409 | Unexpected |")
    print("| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |")
    for key, label in (("get_slots", "GET /slots"), ("post_bookings_contested", "POST /bookings (contested)")):
        for i, t in enumerate(report["results"][key], start=1):
            c = t["counts"]
            print(f"| {label} | {i} | {t['requests']} | {t['median_ms']:.2f} | {t['p95_ms']:.2f} | {c['200']} | {c['201']} | {c['409']} | {c['unexpected']} |")

    if args.json_out:
        Path(args.json_out).write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
