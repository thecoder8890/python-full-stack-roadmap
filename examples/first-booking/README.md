# First Booking Exercise: Duplicate Room & Slot Checker

Catch double bookings in a CSV file using only the Python standard library — no `pip`, Docker, database, or network access required.

## Run It (5-Minute First Success)

Run from the repository root. Start with `clean.csv` so your first run exits with code `0`:

**macOS / Linux:**
```bash
python3 examples/first-booking/check.py examples/first-booking/clean.csv
```

**Windows (Python Launcher):**
```powershell
py -3 examples/first-booking/check.py examples/first-booking/clean.csv
```

Expected output (exit code `0`):
```text
SUMMARY rows=3 unique=3 duplicates=0
```

Now run against `sample.csv`, which contains an intentional duplicate reservation for room `A` in slot `09`:

```bash
python3 examples/first-booking/check.py examples/first-booking/sample.csv
```

Expected output (exit code `1` — signals an intentional duplicate):
```text
DUPLICATE row=4 first=2 room=A slot=09
SUMMARY rows=4 unique=3 duplicates=1
```

Finally, try `invalid.csv` to see malformed-input handling (exit code `2`, printed to `stderr`, no summary):

```bash
python3 examples/first-booking/check.py examples/first-booking/invalid.csv
```

## Input Rules & Exit Codes

- **Encoding & line endings**: UTF-8 (with optional BOM); accepts `LF` and `CRLF`.
- **Header**: Line 1 must be exact `room,slot`.
- **Slots**: Canonical slot identifiers (e.g., `09`, `10`), not dates. A slot is a named time window; two different rooms may book the same slot (`A,09` and `B,09` are both valid).
- **Normalization**: Outer whitespace is trimmed; case and leading zeros are preserved (`09` stays `09`).
- **Strictness**: Empty files, blank lines, missing/extra/empty fields, and embedded newlines are rejected with exit code `2` and no summary output (prior diagnostics are not emitted because validation runs before reporting).
- **Header-only files**: Valid with `SUMMARY rows=0 unique=0 duplicates=0` (exit code `0`).

## How It Works: Tracing `sample.csv`

`check.py` uses a dictionary `first_seen` mapping `(room, slot)` tuples to the physical line number (1-indexed, including the header) where each pair first appeared:

| Line | Raw row | Key `(room, slot)` | Already in `first_seen`? | Dictionary state after row |
| --- | --- | --- | --- | --- |
| 1 | `room,slot` | *(header)* | — | `{}` |
| 2 | `A,09` | `("A", "09")` | No | `{("A", "09"): 2}` |
| 3 | `B,09` | `("B", "09")` | No | `{("A", "09"): 2, ("B", "09"): 3}` |
| 4 | `A,09` | `("A", "09")` | **Yes** (`first=2`) | unchanged — emits `DUPLICATE row=4 first=2 room=A slot=09` |
| 5 | `A,10` | `("A", "10")` | No | `{("A", "09"): 2, ("B", "09"): 3, ("A", "10"): 5}` |

Notice two things:
1. **Why the key must include `room`**: If you keyed only on `slot`, row 3 (`B,09`) would falsely collide with row 2 (`A,09`).
2. **Memory growth**: `first_seen` grows linearly ($O(U)$) with the number of distinct `(room, slot)` keys.

## Why This Dictionary Is Not Enough in Production

A process-local Python dictionary only protects bookings inside one running process. When two web servers (or two worker processes) handle requests simultaneously, each has its own memory. Both can check "is slot `09` free?" and both can say yes.

That is why the flagship booking app enforces uniqueness inside PostgreSQL with a partial unique index. Continue to [Milestone 04: Databases and SQL](../../roadmap/04-databases-and-sql/README.md) or jump straight to the [DRF vs FastAPI comparison](../booking/COMPARISON.md).

## Next Exercise

Ready to modify the code? Try the [independent `--group-by-room` exercise](exercise/README.md), then run the test suite:

```bash
python3 -m unittest examples/first-booking/test_check.py
```
