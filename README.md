# dynamo/log-report — fixed Terminal-Bench 2 (Harbor) task

Parse an Apache-style access log into a small JSON summary report. The complete,
repaired Harbor task lives in [`log-report/`](log-report/).

## What the task does

The agent is given `/app/access.log` (Common Log Format) and must write
`/app/report.json` — a single JSON object with exactly:

- `total_requests` (int) — number of request lines,
- `unique_ips` (int) — distinct client IPs (first field of each line),
- `top_path` (string) — most frequently requested path.

For the shipped log the correct answer is
`{"total_requests": 6, "unique_ips": 3, "top_path": "/index.html"}`.

## Structure

```
log-report/
  task.toml                # TB2 Harbor config; artifacts = ["/app/report.json"]
  instruction.md           # task statement + 5 numbered success criteria
  environment/
    Dockerfile             # base pinned by @sha256 digest; pytest + pytest-json-ctrf baked in
    access.log             # the input log (6 request lines)
  solution/
    solve.sh               # oracle entrypoint -> runs solve.py
    solve.py               # reference solution -> writes /app/report.json
  tests/
    test.sh                # runs pytest; writes /logs/verifier/reward.txt + ctrf.json; exits 0
    test_outputs.py        # 5 tests, one per success criterion
```

## Run

From this directory (needs Docker + the Harbor `harbor` harness):

```bash
harbor run -p log-report -a oracle     # reference solution -> PASS (reward 1)
harbor run -p log-report --agent nop   # no-op agent        -> FAIL (reward 0)
```

The verifier checks the real outcome (`total_requests == 6`, `unique_ips == 3`,
`top_path == "/index.html"`, exact keys, valid JSON) and reports via
`/logs/verifier/reward.txt` + `/logs/verifier/ctrf.json`.

## Defects repaired (from the broken original)

1. `task.toml`: `artifacts` was a string pointing at a non-existent `/app/out.json`;
   now an array matching the real output `["/app/report.json"]`.
2. `environment/Dockerfile`: `FROM python:latest` (unpinned) → base pinned by
   `@sha256` digest.
3. `environment/Dockerfile`: `COPY solution_hint.py` leaked the reference solution
   into the agent image → removed (and the hint file is gone).
4. `tests/test_outputs.py`: only checked the file existed and was non-empty → now
   parses the JSON and asserts the actual `total_requests`, `unique_ips`, `top_path`,
   and exact key set, so a wrong-but-present report fails.
5. `tests/test.sh`: wrote reward to `/app/reward.txt` with no `ctrf.json` → writes
   `/logs/verifier/reward.txt` + `/logs/verifier/ctrf.json` and always exits 0.
6. `instruction.md`: vague ("save your findings") → names the exact output path,
   JSON schema, field semantics, and 5 numbered success criteria that match the tests.
7. `task.toml`: `allow_internet = true` → `false` (no network needed).
