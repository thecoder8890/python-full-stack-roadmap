# Independent Exercise: Group Duplicate Counts by Room

Extend the booking duplicate checker with a `--group-by-room` flag that reports how many duplicate rows occurred for each room, sorted alphabetically by room name.

## Specification

Given a CSV with three occurrences of `A,09` (2 duplicates) and two occurrences of `B,09` (1 duplicate):

```csv
room,slot
A,09
B,09
A,09
B,09
A,09
```

Running with `--group-by-room` should print:

```text
ROOM_DUPLICATES A=2
ROOM_DUPLICATES B=1
SUMMARY rows=5 unique=2 duplicates=3
```

Exit code remains `1` when duplicates exist, `0` when clean (and no `ROOM_DUPLICATES` lines are printed), and `2` on malformed input.

## Concept Check

Before writing code, answer this question in one sentence: **Why can a Python `set` alone detect duplicates, but not report `first=2`?**

<details>
<summary>Hint</summary>

A `set` only tracks membership (`key in seen`), not metadata associated with the first occurrence. To count duplicate repeats per room, use `collections.Counter` (or `dict.get(room, 0) + 1`) over `result.duplicates`, then iterate over `sorted(counts.items())` for deterministic output.

</details>

## Verify Your Solution

Compare your implementation with the tested reference in [`solution.py`](solution.py):

```bash
python3 examples/first-booking/exercise/solution.py --group-by-room examples/first-booking/sample.csv
```
