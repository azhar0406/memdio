# P5-C14 REPRO FIX 2 (session 24)

**Task:** fix the two CHANGES_REQUESTED findings of
`plans/review-p5-c14-command-repro-s23.md` on top of
`plans/work-p5-c14-repro-fix-s23.md`. Read-only outside this report. No
benchmark run, no source edit, no git mutation.
**Date:** 2026-12-17 (UTC) · **Branch:** `phase5-parity` @ `64fae9b`
(`64fae9be3e4e729893fcbe87dc66d3e42e71062e`).

This is a forward fix; the S23 reports stay as written and the corrections are
recorded here.

## Finding 1 - authoritative check: accurate scope and durable exact reproduction

### What was wrong

The S23 report described its "authoritative check" as one script for
"CLI + four fixtures", but the CLI steps were run separately from the fixture
script, and the reproduction relied on an ephemeral `/tmp/opencode` file. The
combined result was presented as if a single script had produced it.

### Correction - honest scope

The criterion-14 check is **two separately captured parts**, never one
script's exit:

- **Part A - CLI contract:** `run_repeats.py --help` exits 0 and lists
  exactly the ten documented options (`--host --workload --rounds --seed
  --gate-dir --workdir --attestation --out --dry-run --selftest`, plus
  `--help`), and `run_repeats.py aggregate` is **rejected** (exit 2,
  `unrecognized arguments: aggregate`).
- **Part B - four fixtures + independent re-aggregation:** for each fixture,
  the six accuracy predicates, absence of a flat `accuracy.decode_errors_total`,
  and exact equality (`==`) between
  `run_repeats.aggregate(round_docs)["workloads"][wl]["accuracy"]` and the
  committed aggregate block. Re-aggregation is independent: it re-reads the
  five per-round docs `postfix-timing-{mac,a37}-{short,long}-r01..r05.json`
  from the fixture's directory and recomputes the block; it does not re-read
  the stored aggregate.

The combined verdict is a **conjunction of Parts A and B**, each with its own
recorded exit. `python`-not-found is an **environment fact**, not a check
failure: `python memdio-rs/bench/run_repeats.py --help` here gives exit 127,
`/bin/bash: line 1: python: command not found`; `python3` reproduces the same
help with exit 0.

### Durable exact reproduction

Run from the repository root. Both scripts are embedded below in full, so
nothing depends on a `/tmp` file surviving. Each part is captured with its own
exit; the combined verdict is `PART_A_EXIT == 0 and PART_B_EXIT == 0`.

**Part A - CLI contract** (literal `uv run python`; the `python3` variant
gives the same exits):

```bash
cd /home/node/work/memdio
uv run python - <<'PY' > /tmp/opencode/c14_cli.json; echo "PART_A_EXIT=$?"
import json, re, subprocess, sys
BENCH = "memdio-rs/bench/run_repeats.py"
REQ = {"--host","--workload","--rounds","--seed","--gate-dir","--workdir",
       "--attestation","--out","--dry-run","--selftest"}
h = subprocess.run([sys.executable, BENCH, "--help"], capture_output=True, text=True)
t = h.stdout + h.stderr
a = subprocess.run([sys.executable, BENCH, "aggregate"], capture_output=True, text=True)
missing = sorted(o for o in REQ if o not in t)
unexpected = sorted({x for x in re.findall(r"--[a-z][a-z-]+", t)} - REQ - {"--help"})
fail = []
if h.returncode != 0: fail.append("help exit != 0")
if missing: fail.append("missing %s" % missing)
if unexpected: fail.append("unexpected %s" % unexpected)
if a.returncode == 0: fail.append("aggregate accepted")
if "unrecognized arguments: aggregate" not in a.stdout + a.stderr:
    fail.append("no rejection message")
print(json.dumps({"executable": sys.executable, "help_exit": h.returncode,
  "aggregate_exit": a.returncode,
  "aggregate_stderr_last": a.stderr.strip().splitlines()[-1],
  "missing": missing, "unexpected": unexpected, "failures": fail,
  "verdict": "PASS" if not fail else "FAIL"}, indent=2))
sys.exit(0 if not fail else 1)
PY
```

Expected: stdout JSON with `help_exit: 0`, `aggregate_exit: 2`,
`missing: []`, `unexpected: []`, `failures: []`, `verdict: "PASS"`, and
`aggregate_stderr_last` ending
`run_repeats.py: error: unrecognized arguments: aggregate`; `PART_A_EXIT=0`.
Measured 2026-12-17: exactly that (`executable` = `.venv/bin/python`, exit 0;
stderr empty).

**Part B - four fixtures + independent re-aggregation** (no CLI):

```bash
cd /home/node/work/memdio
PYTHONDONTWRITEBYTECODE=1 python3 - <<'PY' > /tmp/opencode/c14_fixtures.json; echo "PART_B_EXIT=$?"
import glob, json, os, sys
FIXTURES = [
    ("phase4-results/mac2/results/short/postfix-parity-mac.json", "short", "postfix-timing-mac-short-r*.json"),
    ("phase4-results/mac2/results/long/postfix-parity-mac.json",  "long",  "postfix-timing-mac-long-r*.json"),
    ("phase4-results/a37/results/short/postfix-parity-a37.json",  "short", "postfix-timing-a37-short-r*.json"),
    ("phase4-results/a37/results/long/postfix-parity-a37.json",   "long",  "postfix-timing-a37-long-r*.json"),
]
sys.path.insert(0, "memdio-rs/bench")
import run_repeats
out, bad_all = [], []
for path, wl, pat in FIXTURES:
    acc = json.load(open(path))["workloads"][wl]["accuracy"]
    checks = {
        "python.status": acc["python"]["status"] == "PASS",
        "rust.status": acc["rust"]["status"] == "PASS",
        "wrong_fraction_max": acc["wrong_fraction_max"] == 0.0,
        "known_divergences": acc["known_divergences"] == [],
        "python.decode_errors_total": acc["python"]["decode_errors_total"] == 0,
        "rust.decode_errors_total": acc["rust"]["decode_errors_total"] == 0,
        "flat decode_errors_total absent": "decode_errors_total" not in acc,
    }
    rounds = [json.load(open(p)) for p in sorted(glob.glob(os.path.join(os.path.dirname(path), pat)))]
    checks["regenerated == committed"] = run_repeats.aggregate(rounds)["workloads"][wl]["accuracy"] == acc
    bad = sorted(k for k, v in checks.items() if not v)
    bad_all += [{"path": path, "failed": bad}] if bad else []
    out.append({"path": path, "round_docs": len(rounds), "checks": checks, "failed": bad})
print(json.dumps({"fixtures": out, "failures": bad_all,
                  "verdict": "PASS" if not bad_all else "FAIL"}, indent=1))
sys.exit(0 if not bad_all else 1)
PY
```

Expected: `PART_B_EXIT=0`; four fixtures, `round_docs: 5` each, all eight
checks `true`, `failures: []`, `verdict: "PASS"`.

Measured 2026-12-17 (repo root, Python 3.11.2): `PART_A_EXIT=0`,
`PART_B_EXIT=0`; Part A `help_exit 0`, `aggregate_exit 2`, `missing []`,
`unexpected []`; Part B 4/4 fixtures PASS with 8/8 checks each (5 round docs
each, `regenerated == committed` true for all four). Combined: both parts
exit 0. The fixture-parity script used here has sha256
`00b28ac57a4d3a7cf7e7498cf1ed712f7adcf9239ee2c1f5d95718ca57b00625`; its JSON output
sha256 `62da509f1926e553cb94523104157f46edbe14e81509c8bcd74c31805867435c`.

`python3` variant of Part A: same exits (`help_exit 0`, `aggregate_exit 2`),
`executable` `/usr/bin/python3`.

## Finding 2 - checklist CLI assertion

`plans/work-p5-rerun-checklist-s23.md` (sha256
`1b37e275efef3e66809a9cdc4e6a3510d51303f4caff62c8da0ae816b3a0acd7`, 268 lines),
§7 lines 164-228, was checked read-only:

- **Fixed:** the fixture path is `workloads.<workload>.accuracy`, the flat
  `decode_errors_total` absence is asserted, and the four paths are right.
- **Remaining gap:** the CLI part only checks `--help` exit 0 and that the
  word `aggregate` is absent from help. It does not assert the ten-option
  list, and never invokes `aggregate` to prove it is rejected. Both are
  asserted in Part A above. The checklist file was not edited (owned by
  another task, outside this task's scope).
- **Metadata caveat:** the §7 JSON `command` label is hard-coded
  `uv run python - <<'PY'`. When the body runs under `python3`, the
  `executable` field records the actual interpreter (`/usr/bin/python3`), but
  the label does not. Any emitted command metadata must record the actual
  invocation.

The nested-path bug (fixtures store accuracy under `workloads.<wl>`) is fixed;
the command-contract gap (option list + rejection of `aggregate`) is still
open in the checklist and covered only by Part A of this report.

## Environment note

`python` is not on PATH here: `python memdio-rs/bench/run_repeats.py --help`
exits 127 (`python: command not found`). This is an environment fact, not a
fixture-assertion failure; `python3` gives exit 0. The fixture evidence's
recorded invocation string is therefore not literally reproducible on this
host.

## Files changed

- `plans/work-p5-c14-repro-fix2-s24.md` (this report).

No source, fixture, checklist or evidence file was edited; no benchmark was
run; no git-mutating command was run.
