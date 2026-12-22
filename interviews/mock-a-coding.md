<!-- Generated from data/*.json by scripts/generate_docs.py. Edit data/ and regenerate. -->

# Mock A: 45-Minute Coding Interview

## Timing & Structure

1. **0–5 min**: Clarify CSV booking duplicate requirements (encoding, header, leading zeros, exit codes).
2. **5–20 min**: Implement duplicate detection using a dictionary mapping `(room, slot)` -> first physical line.
3. **20–30 min**: Write edge-case tests (BOM, CRLF, header-only, empty file, blank line, malformed row).
4. **30–40 min**: Discuss memory growth ($O(U)$ distinct keys) and streaming tradeoffs.
5. **40–45 min**: Summarize invariants and why a process-local dict cannot coordinate two web servers.

## Scoring Rubric (0–3 per dimension)

| Dimension | 0 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- |
| Requirement clarity | Jumps to code | Asks 1 question | Clarifies edge cases & exit codes | Defines deterministic contract up front |
| Correctness | Fails happy path | Happy path only | Handles duplicates & malformed input | Strict CSV parsing + clean error separation |
| Test coverage | No tests | 1 manual run | Clean + duplicate + invalid tests | Parametrized edge cases including BOM/CRLF |
| Explanation | Cannot explain | Describes syntax | Explains time/space complexity | Connects limits to DB concurrency invariant |

<details>
<summary>Reference Answer Key</summary>

Compare your implementation against [`examples/first-booking/check.py`](../examples/first-booking/check.py) and [`examples/first-booking/test_check.py`](../examples/first-booking/test_check.py).

</details>
