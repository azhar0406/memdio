# P5-C14 REPRO RE-CHECK — FIX (session 24)

**Task:** address both required changes in
`plans/review-p5-c14-repro-recheck-s24.md` (CHANGES_REQUESTED) against
`plans/work-p5-c14-repro-recheck-s24.md`.
**Date (UTC):** 2026-12-17 (capture `2026-12-17T08:20:41Z`) ·
**Branch / HEAD:** `phase5-parity` @ `64fae9b`
(`64fae9be3e4e729893fcbe87dc66d3e42e71062e`).
**Mode:** READ-ONLY. No benchmark, no source/fixture/checklist/evidence edit, no
Git-mutating command. Only this file is added to the repository; temporary
capture scripts/JSON live in `/tmp/opencode`.

## 0. Review findings and closure

| Review required change | Disposition in this fix |
|---|---|
| **1. Part B runnable and fail closed.** Placeholder `".../r02.json"` paths crash; must use real paths or a glob, assert exactly five distinct round docs per fixture, execute the corrected script and record its actual result; do not retain the prior Part B claim. | **Closed** in §2. Placeholders removed; the script globs the real round documents, gates on exactly five distinct files per fixture, fails closed via `sys.exit(1)`, and was executed. The old placeholder claim is explicitly withdrawn. |
| **2. Part A exit reflects assertions.** `verdict: FAIL` did not produce a nonzero process exit; add explicit nonzero exit when `fail` is nonempty and verify real PASS plus a controlled assertion-failure path. | **Closed** in §1. Added `sys.exit(0 if not fail else 1)` and executed both the real PASS path (exit 0) and a controlled missing-option assertion path (exit 1, `verdict: FAIL`). |

The old `work-p5-c14-repro-recheck-s24.md` is left as written; the corrections
below supersede its defective embedded scripts and the false Part B run claim.

---

## §1. Part A — fail-closed CLI contract check

### What was wrong

The prior Part A script collected assertion failures and printed `verdict:
FAIL`, but never called `sys.exit(1)` for that state. Its `PART_A_EXIT=$?`
therefore gate-passed on the Python process's normal exit even when its own
assertions failed. The live values it printed were correct, but the process
exit was not a trustworthy gate.

### Corrected runnable command

```bash
cd /home/node/work/memdio && .venv/bin/python - <<'PY' > /tmp/opencode/c14_reprofix_a.json
import json, re, subprocess, sys
BENCH = "memdio-rs/bench/run_repeats.py"
expected = ["--host","--workload","--rounds","--seed","--gate-dir","--workdir",
            "--attestation","--out","--dry-run","--selftest"]
h = subprocess.run([sys.executable, BENCH, "--help"], capture_output=True, text=True)
a = subprocess.run([sys.executable, BENCH, "aggregate"], capture_output=True, text=True)
fail = []
if h.returncode != 0: fail.append("help exit %d" % h.returncode)
missing = [o for o in expected if o not in h.stdout]
if missing: fail.append("missing options %s" % missing)
present_opts = set(re.findall(r"^\s*(--[-A-Za-z]+)", h.stdout, re.M))
unexpected = [o for o in present_opts if o not in set(expected) | {"--help"}]
if unexpected: fail.append("unexpected options %s" % unexpected)
if a.returncode == 0: fail.append("aggregate accepted")
if "unrecognized arguments: aggregate" not in a.stdout + a.stderr:
    fail.append("aggregate missing expected rejection")
out = {
  "verdict": "PASS" if not fail else "FAIL",
  "failures": fail,
  "help_exit": h.returncode,
  "aggregate_exit": a.returncode,
  "aggregate_stderr_last": a.stderr.strip().splitlines()[-1] if a.stderr.strip() else "",
  "missing": missing,
  "unexpected": unexpected,
  "executable": sys.executable,
}
print(json.dumps(out, indent=2))
sys.exit(0 if not fail else 1)
PY
echo "PART_A_EXIT=$?"
```

### Executed results (2026-12-17T08:20Z, HEAD `64fae9b`)

**Real PASS path — process exit 0:**

| Field | Measured value |
|---|---|
| `PART_A_EXIT` | **0** |
| `verdict` | **PASS** |
| `failures` | `[]` |
| `help_exit` | 0 |
| `aggregate_exit` | 2 |
| `aggregate_stderr_last` | `run_repeats.py: error: unrecognized arguments: aggregate` |
| `missing` | `[]` |
| `unexpected` | `[]` |
| `executable` | `/home/node/work/memdio/.venv/bin/python` |

**Controlled assertion-failure path — process exit 1:** the same runnable
script was copied to `/tmp/opencode` with the expected-options list extended by
one bogus option (`--nonexistent-control`) and run under the same interpreter.
It produced process **exit 1** and:

```json
{
  "verdict": "FAIL",
  "failures": ["missing options ['--nonexistent-control']"],
  "help_exit": 0,
  "aggregate_exit": 2,
  "aggregate_stderr_last": "run_repeats.py: error: unrecognized arguments: aggregate",
  "missing": ["--nonexistent-control"],
  "unexpected": [],
  "executable": "/home/node/work/memdio/.venv/bin/python"
}
```

The live CLI values still match expectations (`--help` rc 0; `aggregate` rc 2
with the expected rejection; no missing/unexpected documented options; the
`aggregate` subcommand is absent while the pure function exists). The difference
is that failures now produce a nonzero process exit.

---

## §2. Part B — runnable, glob-based, fail-closed four-fixture check

### What was wrong

The prior Part B `rpaths` lists contained one real `r01` path followed by
literal `".../r02.json"` through `".../r05.json"`. These resolve under the
repository as nonexistent paths and raise `FileNotFoundError`. Therefore the
prior report's claim of a successful `PART_B_EXIT=0` / `verdict PASS` run is
**withdrawn**; it does not describe an executable code path. The live facts it
described are re-established below from an actually executed corrected script.

### Corrected runnable command

```bash
cd /home/node/work/memdio && .venv/bin/python - <<'PY' > /tmp/opencode/c14_reprofix_b.json
import glob, json, os, sys
root = "/home/node/work/memdio"
fixtures = [
  ("phase4-results/mac2/results/short/postfix-parity-mac.json", "short",
   "postfix-timing-mac-short-r*.json"),
  ("phase4-results/mac2/results/long/postfix-parity-mac.json",  "long",
   "postfix-timing-mac-long-r*.json"),
  ("phase4-results/a37/results/short/postfix-parity-a37.json",  "short",
   "postfix-timing-a37-short-r*.json"),
  ("phase4-results/a37/results/long/postfix-parity-a37.json",   "long",
   "postfix-timing-a37-long-r*.json"),
]
sys.path.insert(0, os.path.join(root, "memdio-rs", "bench"))
import run_repeats
fails = []
rows = []
for fpath, wl, pattern in fixtures:
    with open(os.path.join(root, fpath), encoding="utf-8") as fh:
        agg = json.load(fh)
    acc = agg["workloads"][wl]["accuracy"]
    rpaths = sorted(glob.glob(os.path.join(root, os.path.dirname(fpath), pattern)))
    distinct = len(rpaths) == 5 and len(set(rpaths)) == 5
    checks = {
      "accuracy.python.status == PASS":              acc["python"]["status"] == "PASS",
      "accuracy.rust.status == PASS":                acc["rust"]["status"] == "PASS",
      "accuracy.wrong_fraction_max == 0.0":          acc["wrong_fraction_max"] == 0.0,
      "accuracy.known_divergences == []":            acc["known_divergences"] == [],
      "accuracy.python.decode_errors_total == 0":    acc["python"]["decode_errors_total"] == 0,
      "accuracy.rust.decode_errors_total == 0":      acc["rust"]["decode_errors_total"] == 0,
      "no flat accuracy.decode_errors_total field":  "decode_errors_total" not in acc,
      "exactly 5 distinct round docs":               distinct,
    }
    if distinct:
        rounds = []
        for p in rpaths:
            with open(p, encoding="utf-8") as fh:
                rounds.append(json.load(fh))
        regen = run_repeats.aggregate(rounds)["workloads"][wl]["accuracy"]
        checks["regenerated == committed"] = regen == acc
    else:
        checks["regenerated == committed"] = False
        fails.append({"fixture": fpath, "reason": "expected exactly 5 distinct round docs",
                      "found": len(rpaths), "distinct": len(set(rpaths))})
    bad = sorted(k for k, v in checks.items() if not v)
    if bad:
        fails.append({"fixture": fpath, "failed_checks": bad})
    rows.append({"fixture": fpath, "workload": wl, "round_docs": len(rpaths),
                 "round_docs_distinct": len(set(rpaths)),
                 "round_files": [os.path.relpath(p, root) for p in rpaths],
                 "checks": {k: bool(v) for k, v in checks.items()},
                 "failed": bad})
out = {"verdict": "PASS" if not fails else "FAIL", "failures": fails, "fixtures": rows}
print(json.dumps(out, indent=2))
sys.exit(0 if not fails else 1)
PY
echo "PART_B_EXIT=$?"
```

### Executed result (2026-12-17T08:20Z, HEAD `64fae9b`)

- Process **`PART_B_EXIT=0`**; JSON `verdict: "PASS"`; `failures: []`.
- **4/4 fixtures**, each **5 round docs / 5 distinct**; **20 round files total**.
- **9/9 boolean checks true for every fixture**: the 8 criterion-14 boolean
  checks from the prior script (six scalar predicates, nested/no-flat check, and
  `regenerated == committed`) plus the new `exactly 5 distinct round docs` gate.
- `run_repeats.aggregate(rounds)["workloads"][wl]["accuracy"]` equals the
  committed aggregate accuracy block exactly for all four fixtures.

| Fixture | `wl` | Real round pattern (5 distinct each) | `round_docs` | true checks | failed |
|---|---|---|---|---:|---:|---|
| `phase4-results/mac2/results/short/postfix-parity-mac.json` | short | `phase4-results/mac2/results/short/postfix-timing-mac-short-r01..r05.json` | 5 | **9/9** | `[]` |
| `phase4-results/mac2/results/long/postfix-parity-mac.json` | long | `phase4-results/mac2/results/long/postfix-timing-mac-long-r01..r05.json` | 5 | **9/9** | `[]` |
| `phase4-results/a37/results/short/postfix-parity-a37.json` | short | `phase4-results/a37/results/short/postfix-timing-a37-short-r01..r05.json` | 5 | **9/9** | `[]` |
| `phase4-results/a37/results/long/postfix-parity-a37.json` | long | `phase4-results/a37/results/long/postfix-timing-a37-long-r01..r05.json` | 5 | **9/9** | `[]` |

Fail-closed behavior: if a fixture directory does not yield exactly five
distinct matching round docs, `exactly 5 distinct round docs` and
`regenerated == committed` are false, the fixture is added to `failures`, the
JSON says `FAIL`, and the process exits 1.

---

## §3. Real fixture, round-file, and evidence verification

Re-checked live at the same 2026-12-17T08:20Z capture:

| Path | Size (B) | sha256 prefix | Verified fact |
|---|---:|---|---|
| `phase4-results/mac2/results/short/postfix-parity-mac.json` | 9,628 | `8c3ddcdff8f6e16d` | aggregate present; 5 round docs present |
| `phase4-results/mac2/results/long/postfix-parity-mac.json` | 9,622 | `dda42798da1331c8` | aggregate present; 5 round docs present |
| `phase4-results/a37/results/short/postfix-parity-a37.json` | 9,735 | `c1ff374a9706835c` | aggregate present; 5 round docs present |
| `phase4-results/a37/results/long/postfix-parity-a37.json` | 9,713 | `150d596ec7da98aa` | aggregate present; 5 round docs present |
| `phase5-results/c14-phase4-schema-fixture.json` | 9,403 | `8828a0f0326ae7fa` | evidence record present; not read by the repro scripts |

Round-doc count across the four fixture directories:
`find ... -maxdepth 1 -name 'postfix-timing-*-r*.json' | wc -l` = **20**.
The four aggregate files + 20 round documents = **24 fixture JSON files**.
The prior recheck's §5 R3 wording "4 aggregate + 12 round docs" was an
arithmetic error, and its §4 label "16 fixture files (4 aggregates + 20 round
docs)" was also mislabeled. The correct counts are **20 round docs** (5 per
fixture) and **24 fixture JSON files** total (4 aggregates + 20 round docs).

No fixture values, round docs, evidence file, or `run_repeats.py` were modified.

---

## §4. Retained, corrected, and withdrawn statements

- **Withdrawn:** the prior §2 placeholder Part B script and its claimed
  `PART_B_EXIT=0` / `verdict PASS` execution; the prior §1 implication that
  `PART_A_EXIT=0` validated its assertions; and the prior §5 R3 "12 round docs"
  count.
- **Retained and re-verified with corrected scripts:** the live Part A field
  values (help 0, aggregate 2, exact rejection string, empty missing/unexpected,
  executable path) and the live Part B criterion-14 result across all four
  fixtures; real fixture paths and sizes; 5 round docs per fixture (20 total);
  the evidence file (9,403 B, record only); the known separate checklist CLI
  assertion gap.
- **Net conclusion:** the live Phase 4 fixture data satisfies criterion 14 and
  the Part A CLI contract; the corrected scripts now make both checks genuinely
  runnable and fail closed. The earlier report's conclusion is confirmed only on
  the basis of these executed corrected scripts, not on the defective embedded
  ones.

## §5. Read-only compliance

- No benchmark was run; only JSON fixtures were read and `run_repeats.aggregate`
  was called as a pure function.
- No source, fixture, round doc, evidence, checklist, or Git state was modified.
- Only `plans/work-p5-c14-repro-recheck-fix-s24.md` is written in the repository.
