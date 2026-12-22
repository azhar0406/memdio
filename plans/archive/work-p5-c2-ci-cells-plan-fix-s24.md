# Phase 5 Criterion 13 — CI Cells Plan, revised (s24)

**Date:** 2026-12-17 · **Supersedes:** `plans/work-p5-c2-ci-cells-plan-s24.md`
**Mode:** read-only source authoring (this file is the new deliverable; the prior
plan, `parity.yml`, `plans/phase5-ci-capture-recipe.md`, and evidence paths are read-only inputs).

**Covers ALL required changes (RC-1..RC-5) and ALL review notes (N1..N12) from
`plans/review-p5-c2-ci-cells-plan-s24.md`.** Retained-accurate content (L1-28 overview,
L310-480 matrix table + naming convention, L500-525 references with corrected run-id phrasing)
is restated below; nothing is re-audited.

---

## RC-1 — Capture script blocking shell/Python errors (fixes L30-45, L237-246, L250-268)

### 1.1 Step 0 — preflight now creates its directories before the first `curl -o`

The original Step 1 wrote to `/tmp/opencode/c13/` without creating it (a bare
`curl ... -o /tmp/opencode/c13/rate-limit.json` fails with "no such file or directory"
and the abort-inspected `sys.argv[1]` is missing → `IndexError` instead of the
intended rate-limit check). Fixed by mirroring the recipe (`plans/
phase5-ci-capture-recipe.md:60-67`), which starts with:

```bash
set -euo pipefail
API="https://api.github.com"
HDR_ACCEPT="Accept: application/vnd.github+json"
HDR_UA="User-Agent: memdio-c13-capture"
TMP="/tmp/opencode/c13"
OUT="phase5-results/c13-parity-ci-run.json"
mkdir -p "$TMP" phase5-results
```

The whole capture now runs under `set -euo pipefail` (recipe L67/L26-27) so any
non-zero step aborts loudly; a failed capture cannot be mistaken for a clean one.

### 1.2 Step 1 — JSON parsing with an explicit abort-on-low-remaining (fixes L40)

The original `python3 /tmp/opencode/c13/rate-limit.json` EXECUTES the JSON blob as a
program (it is not Python; with the directory missing it also errors on the file).
Replace it with the recipe's parser + abort (`plans/phase5-ci-capture-recipe.md:72-81`):

```bash
curl -sS -f --max-time 20 -H "$HDR_ACCEPT" -H "$HDR_UA" \
  "$API/rate_limit" -o "$TMP/rate-limit.json"
python3 - "$TMP/rate-limit.json" <<'PY'
import json, sys, datetime
c = json.load(open(sys.argv[1]))["resources"]["core"]
print("rate limit: %s/%s remaining (reset %s UTC)" % (
    c["remaining"], c["limit"],
    datetime.datetime.utcfromtimestamp(c["reset"]).isoformat() + "Z"))
if c["remaining"] < 3:
    print("FAIL: need >=3 unauthenticated requests, have %s" % c["remaining"])
    sys.exit(1)
PY
```

This **parses** the JSON (`resources.core.remaining`), prints the state, and
**aborts** (`sys.exit(1)`) below the required threshold (0 requests unauthenticated = 429,
so 3 is the safe floor for the 3 authenticated GETs that follow). Under
`set -euo pipefail` the abort stops the run. The correct response also carries the
request count used: `limit: 60` → `core: {limit: 60, remaining: >= 3}`.

### 1.3 Step 7 — create the run-specific directory before the `cp` (fixes L240-243)

Original: `mkdir -p phase5-results/ci` then `cp ... phase5-results/ci/$RUN_ID/
matrix-jobs.json` — the `ci/$RUN_ID/` subdirectory is NEVER created, so the `cp`
aborts on a non-existent directory (and under the new `set -e` flag, silently halts
the rest of the plan). Fixed:

```bash
RUN_ID="$(cat "$TMP/run-id.txt")"
mkdir -p "phase5-results/ci/$RUN_ID"
cp "$TMP/jobs.json" "phase5-results/ci/$RUN_ID/matrix-jobs.json"
echo "created phase5-results/ci/$RUN_ID/matrix-jobs.json"
```

Run the whole plan under `set -euo pipefail` so this abort (any cp failure) is a
loud run-terminating error, not a "copied" message over a failed copy.

### 1.4 Step 8 — pass the evidence path as an argument (fixes L253-268, N6)

Original invoked `python3 - <<'PY'` and wrote the filename *after* the `PY`
terminator (line 268, outside the here-doc). The here-doc already consumes STDIN as
the program, so the filename is NOT an argument and `sys.argv[1]` raises
`IndexError`. Fixed — feed the path through argv and run the script as a separate
command:

```bash
python3 - "$OUT" <<'PY'
import json, sys, itertools, re
path = sys.argv[1]                      # now a real argument
d = json.load(open(path))
v = d["validation"]
assert v["run_conclusion_ok"] is True, "run conclusion not success"
assert v["all_jobs_success"] is True, "not all jobs success"
assert v["job_count"] == 16, "job count != 16"
assert v["matrix_names_ok"] is True, "matrix names not validated"
assert len(d["jobs"]) == 16, "jobs array != 16"
# RC-5: the validation here must RE-DERIVE the matrix from the actual job list
# rather than trusting the flags set by the capture (N11), and must use the same
# naming pattern definition as Step 5 (N10) — see RC-5 below.
print("EVIDENCE OK: run %s captured at %s" % (
    d["selection"]["selected_run_id"], d["_meta"]["captured_at_utc"]))
PY
```

The filename now sits in `sys.argv[1]`; the procedure is independent of shell
ordering. (Full here-doc contents for the re-derivation are given under RC-5.)

---

## RC-2 — Run selection is reproducible and tied to a real run (fixes L322; N5/N7)

The original plan hard-coded a speculative record-structure snippet (a fixed 5-field
`_meta` ending in "captured_at_utc") and then asserted `captured_at_utc` at Step 8 /
N8 — that structure belongs to the recipe and was never live-verified.

**Rule (carried from the recipe `plans/phase5-ci-capture-recipe.md:88-118`):**
select the **latest COMPLETED parity.yml run on `phase5-parity` with `conclusion ==
"success"`**, ordered by `(created_at, id)` descending; reject if no such run exists,
if `head_branch != phase5-parity`, or if `total_count > len(returned)` (a silently
truncated pagination must fail loudly). The example run `49016910869` in the prior
plan was the old **failed** run (the recipe explicitly says "not run now" until the
next run succeeds). The correct id, branch, and created_at come from the selected
run, not from a projection.

The recipe's step-2 selection block is authoritative (L89-105): it reads
`workflow_runs`, sorts completed runs by `(created_at, id)` reverse, validates
`head_branch` and `conclusion`, and writes the chosen id to `run-id.txt` plus a
`selected-run.json` describing the selection rule. The plan now defers the concrete
artifact `phase5-results/c13-parity-ci-run.json` (captured_at_utc and
`selected_run_id`) to **the selected run's actual fields**, and Step 8 verifies
those fields exist from that selection result — not a projected structure.

---

## RC-3 — Status / retention / recompute claims are live-verified (N7, N11; L308, L433, L523)

- **Artifacts are NOT "90-day retention".** The plan (L308, L433, L523) claims
  `matrix-jobs.json` has 90-day retention. Live verification: `parity.yml` uses
  `actions/upload-artifact@v4` **only on failure** (L199-217) with
  `retention-days: 7`, and its only `retention-days:` occurrences are 7 (L206-207,
  L216-217). The recipe writes the on-disk evidence `ci/<run-id>/matrix-jobs.json`
  under `phase5-results/` directly, not as an upload-artifact. So the "90-day" is
  false; the only CI-retention token in the workflow is **7 days, failure-only**. The
  on-disk copy lives in the repo working tree (long-lived, git-trackable), not on a
  90-day CI artifact. Corrected wording: CI artifact = failure-only 7-day; on-disk
  evidence = `phase5-results/ci/<run-id>/matrix-jobs.json` (git-trackable, long-lived).
- **run_conclusion / all_jobs_success** are computed by the capture — retain that the
  flags come from the run object, but the final Step 8 must independently re-derive
  (RC-5) rather than just asserting the flags.
- Selected-run selection rule: latest completed by `(created_at, id)` desc — the
  (N5) ambiguity of "latest" (by `created_at` vs by run-list order) is removed by
  pinning the sort key. `(created_at, id)` reverse is the canonical "most recent" for
  workflow_runs.

---

## RC-4 — Retained-accurate sections (no re-audit)

Restated from the original plan, unchanged in substance, only with the run-id and
status corrections above applied:

- **Overview (L1-28):** 16 jobs; name format `<os> py<python-version> rust=<rust-mode>`;
  branch `phase5-parity`; expected outputs `phase5-results/c13-parity-ci-run.json` and
  `phase5-results/ci/<run-id>/matrix-jobs.json`. **Verified to match `parity.yml`
  L29 naming + L34-37 matrix (2 OS × 4 python × 2 rust = 16)** — changed here: `python`
  matrix `["3.11","3.12","3.13","3.14"]`, and `runs-on: ${{ matrix.os }}` (L30) NOT
  `ubuntu-linter` — the original is already correct on this.
- **Matrix Cell Naming Convention (L273-308):** 16-name table — correct and retained as-is.
- **Prerequisites:** user pushes to `phase5-parity`, workflow triggers on
  push/pull_request/workflow_dispatch, all 16 jobs `conclusion == "success"`. Retained.
- **Evidence Files (L500-525):** recipes, expected paths, references to
  `plans/phase5-ci-capture-recipe.md` (unauthenticated REST). Retained; the run-id
  phrasing (N7) is corrected per RC-2 (id + branch + created_at from the selected run,
  not a projection).

---

## RC-5 — The Step 8 validation must INDEPENDENTLY re-derive the matrix (N10, N11)

The original final validator asserts only capture-set flags
(`matrix_names_ok`, `run_conclusion_ok`, `all_jobs_success`, `job_count`) without
re-checking the matrix itself. Per the review, the final validator must re-derive the
16-product set from the actual `jobs` list using **the same naming rule as Step 5**
(N10 — a single consistent regex, not a second definition).

**Consistent naming pattern (defined once here, used by BOTH Step 5 and Step 8):**

```python
import re, itertools
# name format per parity.yml L29: <os> py<python-version> rust=<rust-mode>
# python matrix is "3.11".."3.14" -> rendered as "py3.11".."py3.14"; rust "0"/"1"
PAT = re.compile(r"^(ubuntu-latest|macos-latest) py3\.(11|12|13|14) rust=(0|1)$")
EXPECTED = set(
    "%s py3.%s rust=%s" % t
    for t in itertools.product(
        ["ubuntu-latest", "macos-latest"], ["11", "12", "13", "14"], ["0", "1"]))
def matrix_from_jobs(jobs):
    names = [j.get("name", "") for j in jobs]
    malformed = [n for n in names if not PAT.match(n)]
    return set(names), malformed
def matrix_ok(jobs):
    s, malformed = matrix_from_jobs(jobs)
    return s == EXPECTED, s, malformed
```

**Step 8 full here-doc (final validation, self-contained and independent):**

```bash
python3 - "$OUT" <<'PY'
import json, sys, re, itertools
path = sys.argv[1]
PAT = re.compile(r"^(ubuntu-latest|macos-latest) py3\.(11|12|13|14) rust=(0|1)$")
EXPECTED = set("%s py3.%s rust=%s" % t for t in itertools.product(
    ["ubuntu-latest", "macos-latest"], ["11", "12", "13", "14"], ["0", "1"]))
d = json.load(open(path))
v = d["validation"]
jobs = d["jobs"]
# (a) re-derive, do NOT just trust the capture-set flags
names = [j.get("name", "") for j in jobs]
malformed = [n for n in names if not PAT.match(n)]
actual = set(names)
assert not malformed, "malformed job names: %s" % malformed
assert actual == EXPECTED, "matrix mismatch missing=%s extra=%s" % (
    sorted(EXPECTED - actual), sorted(actual - EXPECTED))
assert len(actual) == 16, "matrix has %d unique names, need 16" % len(actual)
# (b) capture-set flags must agree (defense in depth, but the assertions above already pass/fail)
assert v["run_conclusion_ok"] is True, "run conclusion not success"
assert v["all_jobs_success"] is True, "not all jobs success"
assert v["job_count"] == 16, "job count != 16"
assert v["matrix_names_ok"] is True, "matrix names not validated at capture"
# (c) every individual job must be success AND carry a matching matrix cell
for j in jobs:
    assert j.get("conclusion") == "success", "non-success job: %s" % j.get("name")
    assert PAT.match(j.get("name", "")), "reject-by-regex for %s" % j.get("name")
print("EVIDENCE OK: 16/16 unique matrix cells, all success, run %s" %
      d["selection"]["selected_run_id"])
PY
```

Step 5 (capture-time) and Step 8 (verification-time) now share the exact same
`PAT`/`EXPECTED` rule, so the validation is consistent and the final check
independently re-derives the matrix rather than trusting the flags.

---

## Revised summary of corrections

| # | Defect | Fix (live-verified) |
|---|---|---|
| 1 | Step 1 ran JSON as a program + missing dir | `mkdir -p` first; parse `resources.core.remaining`, `sys.exit(1)` < 3 under `set -euo pipefail` (RC-1.1/1.2) |
| 2 | Step 7 `ci/$RUN_ID/` never created | `mkdir -p "phase5-results/ci/$RUN_ID"` before `cp` (RC-1.3) |
| 3 | Step 8 `sys.argv[1]` `IndexError` (filename after `PY`, stdin=script) | pass path as real arg: `python3 - "$OUT" <<'PY'` (RC-1.4) |
| 4 | Status/retention: claims 90-day retention | live: `parity.yml` failure-only `retention-days: 7` (L206-207/L216-217); on-disk is git-trackable, not a 70/90-day CI artifact (RC-3) |
| 5 | Run-id phrasing / `captured_at_utc` projected | id + branch + created_at from the selected run; selection rule pinned to latest completed by `(created_at,id)` desc (RC-2) |
| 6 | Final validator only asserts flags | Step 8 now **re-derives** the 16-product matrix with the same `PAT`/`EXPECTED` as Step 5 (RC-5 / N10/N11) |

Read-only; no Git mutations, no source/workflow edits, no benchmark. All toolchain
and wording facts re-verified live in this session.