# Phase 4 Bench Tooling — Test/Lint Health Report

**Date**: 2026-12-12
**Interpreter**: Python 3.14.6 (`/Users/azhar/Documents/E-Drive/Projects/memdio/.venv/bin/python`)
**pytest**: 9.1.1
**ruff**: 0.15.20

## 0. Crosscheck test file status

`memdio-rs/bench/test_stats_crosscheck.py` is already real pytest style:

- 7 parametrized test groups (`@pytest.mark.parametrize`) covering median,
  `quantile_type7` (p = 0.0/0.1/0.25/0.5/0.75/0.9/1.0), `iqr_bounds`,
  `clipped_range`, `speedup_median`, `speedup_per_round`, and `stability`
  boundaries (0.05 / 0.10 / 0.1001 / 0.15), plus empty/single-value inputs.
- Fixed seed `20261212`; 200 random cases per function.
- 1,453 differential cases + 1 case-count guard = 1,454 tests.
- No `print()` calls, no custom runner.
- The ad-hoc runner `memdio-rs/bench/simple_crosscheck.py` is absent (already
  deleted). No conversion needed; no file changed for this task.

## 1. Commands run (exact)

```
.venv/bin/python -m pytest memdio-rs/bench -q
.venv/bin/python -m ruff check memdio-rs/bench
.venv/bin/python -m pytest tests -q
```

## 2. Summary lines

| Command | Summary |
|---|---|
| `pytest memdio-rs/bench -q` | **3 failed, 2927 passed in 16.20s** |
| `ruff check memdio-rs/bench` | **Found 4 errors.** (2 fixable) |
| `pytest tests -q` | **373 passed, 1 skipped, 1 warning in 8.27s** |

### Bench-suite failures per file

| File | Failures |
|---|---|
| `memdio-rs/bench/test_results_to_claims.py` | 3 failed |
| all other bench test files | 0 |

Failing tests (all in `test_results_to_claims.py`):

- `test_refusal_n_below_5`
- `test_refusal_no_per_round_samples`
- `test_non_proxy_emit_semantic_note`

## 3. Findings (not fixed here)

### FINDING 1 — `codec-speedup` claim emitted when `n < 5` / no per-round samples

Affects: `test_refusal_n_below_5`, `test_refusal_no_per_round_samples`.

Failing assertions:

```
test_refusal_n_below_5:
    assert claims == []
E   AssertionError: assert [Claim(... metric='codec-speedup', value='0.9780x', n=5 ...)] == []

test_refusal_no_per_round_samples:
    assert not any(c.metric.startswith("codec-") for c in claims)
E   assert not True
```

Root cause: in `memdio-rs/bench/results_to_claims.py`, the per-backend
`codec-python` / `codec-rust` claims are gated by
`if not per_round_ok or not isinstance(n, int) or n < MIN_ROUNDS: ... continue`
(lines ~226–235), but the derived speedup block (lines ~252–278) is guarded only
by `if isinstance(spd_med, (int, float)) and spd_med > 0:` and `stable`. It never
re-checks `per_round_ok` or `n >= MIN_ROUNDS`, so a `codec-speedup` claim is
always appended (its `n` is `len(speedup_per_round)` = 5, masking the real n=4).

Minimal reproducer:

```python
import sys; from pathlib import Path
sys.path.insert(0, "memdio-rs/bench")
import results_to_claims as rtc
doc = {
  "schema":"postfix-parity-v1","host_alias":"mac","status":"COMPLETE",
  "scope":{"e3_contract":"B","semantic_claim_status":"WITHDRAWN_SCOPE_B"},
  "environment":{"wheel_sha256":{"memdio_rs":"a"*64,"memdio":"b"*64}},
  "claims":[{"id":"codec_speedup","text":"x"},{"id":"semantic_1_3x","text":"x"}],
  "workloads":{"long":{
    "round_files":["r1.json"],"rounds_valid":4,"claim_eligible":False,
    "codec":{"python":{"n":4,"median_ms":3.1,"iqr":[3,3.2]},
             "rust":{"n":4,"median_ms":3.2,"iqr":[3.1,3.3],"available":True},
             "speedup_median":0.978,"speedup_per_round":[0.978]*5,
             "stability":{"status":"STABLE"}},
    "semantic":{"python":{"n":4,"median_ms":15,"proxy":False},
                "rust":{"measured":False},"status":"WITHDRAWN_SCOPE_B"}}}}
claims, refusals = rtc.extract_claims(doc,"mac",Path("x.json"),"sha","")
print([(c.metric,c.value,c.n) for c in claims])
# -> [('codec-speedup', '0.9780x', 5)]   (expected: [])
```

### FINDING 2 — semantic claim never emitted for `status="WITHDRAWN_SCOPE_B"` with proxy=False

Affects: `test_non_proxy_emit_semantic_note`.

Failing assertion:

```
test_non_proxy_emit_semantic_note:
    assert any(c.metric.startswith("semantic") for c in claims)
E   assert False
```

Root cause: the semantic emission block (lines ~296–308) only fires when
`sem_st == "NOT_MEASURED_SCOPE_B"`. The fixture default (and the doc-level
`scope.semantic_claim_status`) uses `"WITHDRAWN_SCOPE_B"`, which does not match
that literal, so with `proxy=False` no semantic claim (and no refusal) is
produced. The emission guard and the fixture/scope status vocabulary have
drifted apart.

Minimal reproducer:

```python
import sys; from pathlib import Path
sys.path.insert(0, "memdio-rs/bench")
import results_to_claims as rtc
doc = {
  "schema":"postfix-parity-v1","host_alias":"mac","status":"COMPLETE",
  "scope":{"e3_contract":"B","semantic_claim_status":"WITHDRAWN_SCOPE_B"},
  "environment":{"wheel_sha256":{"memdio_rs":"a"*64,"memdio":"b"*64}},
  "claims":[{"id":"codec_speedup","text":"x"},{"id":"semantic_1_3x","text":"x"}],
  "workloads":{"long":{
    "round_files":["r1.json","r2.json","r3.json","r4.json","r5.json"],
    "rounds_valid":5,"claim_eligible":True,
    "codec":{"python":{"n":5,"median_ms":3.1,"iqr":[3,3.2]},
             "rust":{"n":5,"median_ms":3.2,"iqr":[3.1,3.3],"available":True},
             "speedup_median":0.978,"speedup_per_round":[0.978]*5,
             "stability":{"status":"STABLE"}},
    "semantic":{"python":{"n":5,"median_ms":15,"proxy":False},
                "rust":{"measured":False},"status":"WITHDRAWN_SCOPE_B"}}}}
claims, refusals = rtc.extract_claims(doc,"mac",Path("x.json"),"sha","")
print([(c.metric,c.value) for c in claims if c.metric.startswith("semantic")])
print([(r.metric, r.reason[:40]) for r in refusals if r.metric.startswith("semantic")])
# -> []     (expected: a semantic claim with "WITHDRAWN")
# -> []     (no refusal either)
```

## 4. Ruff output (`ruff check memdio-rs/bench`)

```
E701 Multiple statements on one line (colon)
  --> memdio-rs/bench/results_to_claims.py:44:28
   |
44 | class InputError(Exception): pass
   |                            ^

F541 [*] f-string without any placeholders
   --> memdio-rs/bench/results_to_claims.py:418:25
    |
418 |                        f"numeric timing statement lacking the context triple")
    |                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove extraneous `f` prefix

F541 [*] f-string without any placeholders
   --> memdio-rs/bench/results_to_claims.py:444:19
    |
444 |             print(f"FAIL: " + str(len(vs)) + " line(s) carry a numeric timing "
    |                   ^^^^^^^^^
help: Remove extraneous `f` prefix

F841 Local variable `text` is assigned to but never used
   --> memdio-rs/bench/test_results_to_claims.py:266:5
    |
266 |     text = mp.read_text(encoding="utf-8")
    |     ^^^^
help: Remove assignment to unused variable `text`

Found 4 errors.
[*] 2 fixable with the `--fix` option (1 hidden fix can be enabled with the `--unsafe-fixes` option).
```

## 5. Repo suite (`pytest tests -q`)

```
373 passed, 1 skipped, 1 warning in 8.27s
```

No failures. The single warning is an external `StarletteDeprecationWarning`
about `httpx` usage in `fastapi.testclient` (site-packages, not our code).

## 6. Bottom line

- Crosscheck (`test_stats_crosscheck.py`, 1,454 tests) and stats-reference
  (`test_stats_reference.py`) suites are green; all bench tests pass except the
  three `test_results_to_claims.py` cases below.
- 3 genuine failures in `test_results_to_claims.py` (FINDING 1 and FINDING 2),
  reported as findings with minimal reproducers; **not fixed here** per task
  scope.
- 4 ruff errors in the bench dir (2 real-code E701/F541, 2 F541/F841), reported;
  **not fixed here**.
- Repo `tests/` suite green: 373 passed, 1 skipped.
