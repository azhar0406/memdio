# WORK — PHASE5-C14-COMMAND-REPRO-CHECK (session 23)

**Task:** reproduce the criterion-14 commands from `phase5-results/c14-phase4-schema-fixture.json`
and `plans/phase5-exit-criteria.md` against the current live fixtures; verify the checklist statement
that "the c14 command fails on real fixtures"; capture exact command/output/exit.
**Date:** 2026-12-17 03:56Z · **Branch:** `phase5-parity` @ `64fae9b` · **Mode:** read-only.
No fixture, evidence file or source was edited; no git mutating command was run.

## Verdict

1. **The review's statement is TRUE for the checklist's own c14 script as it stood when reviewed:**
   it asserts a top-level `accuracy` key that the committed fixtures do not have, and it fails on the
   **first** fixture with `AssertionError` (exit 1). Proven below with the block extracted verbatim
   before the checklist was repaired.
2. **The statement is FALSE for the criterion-14 check as specified in the exit criteria and in the
   c14 evidence:** that check is the CLI contract plus the six `workloads.<wl>.accuracy` predicates
   plus re-aggregation equality, and it **PASSes all four fixtures, exit 0**, with exact equality
   between the regenerated and committed accuracy blocks.
3. `plans/work-p5-rerun-checklist-s23.md` was revised concurrently (mtime 2026-12-17 03:55Z) and its
   new §7 command already uses `workloads.<wl>.accuracy`, so the old failing script is no longer in
   the file. The revised §7 command was reproduced and **passes, exit 0**.
4. The checklist §7 CLI assertion is **incomplete** (review change 2): it checks only that
   `--help` exits 0 and the word `aggregate` is absent. It does not assert the ten-option
   contract nor that `aggregate` invocation is rejected (exit 2). §A of this report
   verifies both; §B records the gap.
5. **`phase5-results/c14-phase4-schema-fixture.json` remains accurate for the current tree** (every
   recorded `observed` value matches live; all four round-doc sets present), so it was **not edited**.

## Commands, outputs, exits

| # | command | exit | output |
|---|---|---:|---|
| 1 | `python memdio-rs/bench/run_repeats.py --help` (the fixture's recorded invocation string) | **127** | `/usr/bin/sh: python: not found` — no `python` on PATH; use `python3` |
| 2 | `python3 memdio-rs/bench/run_repeats.py --help` | **0** | options exactly `--host --workload --rounds --seed --gate-dir --workdir --attestation --out --dry-run --selftest`; no `aggregate` |
| 3 | `python3 memdio-rs/bench/run_repeats.py aggregate` | **2** | `run_repeats.py: error: unrecognized arguments: aggregate` (no subparsers in the parser) |
| 4 | checklist c14 block, verbatim (`python -c "…"`) | **127** | `python: not found` |
| 5 | same block with `python3` | **1** | `Traceback … AssertionError` at `assert 'accuracy' in d` (line 21 of the extracted script) — fails on `phase4-results/mac2/results/short/postfix-parity-mac.json`, the first fixture |
| 6 | fixture/reaggregation script (`/tmp/opencode/c14_check.py`, sha256 below) — **fixtures only**, it does not run the CLI | **0** | all four fixtures: six predicates PASS, flat field absent, `run_repeats.aggregate` equality exact |
| 7 | durable combined reproduction, §A below (`python3` heredoc, CLI steps + fixtures, each exit recorded inside the JSON) | **0** | CLI help exit 0; `aggregate` invocation exit 2; 4/4 fixtures PASS; `verdict PASS`, `failures []` |
| 8 | revised checklist §7 heredoc, literal `uv run python` (checklist lines 175–225) | **0** | valid JSON: `verdict PASS`, `exit_code 0`, `failures []`, 4/4 fixtures PASS, CLI PASS; `executable` = `.venv/bin/python` |
| 9 | same checklist §7 heredoc run as `python3` (line 1 substitution only) | **0** | identical PASS JSON; `executable` = `/usr/bin/python3` |

Scope note on row 6: the earlier wording "CLI + four fixtures" overstated that script.
It only checks the fixtures and re-aggregation. The CLI was verified by rows 1–3 and is
now also verified inside the durable script (§A). Row 6's fixture result is unchanged.

Command 5's failure is the exact one the review describes: the committed `postfix-parity-v1` files
store accuracy at `workloads.<short|long>.accuracy`; `'accuracy' in d` is `False`
(`d['accuracy']` would raise `KeyError: 'accuracy'`).

## Authoritative criterion-14 reproduction (live, 2026-12-17)

Source: `plans/phase5-exit-criteria.md` criterion 14 (seven checks, four fixtures, re-aggregation via
the pure function `run_repeats.aggregate(round_docs)`) and
`phase5-results/c14-phase4-schema-fixture.json` (`cli_subcommand_check` + four `fixtures`).

| fixture | schema | accuracy path | six predicates | flat `decode_errors_total` absent | re-aggregation equality |
|---|---|---|---|---:|---|
| `phase4-results/mac2/results/short/postfix-parity-mac.json` | `postfix-parity-v1` | `workloads.short.accuracy` | PASS | yes | **exact** (`==` True) |
| `phase4-results/mac2/results/long/postfix-parity-mac.json` | `postfix-parity-v1` | `workloads.long.accuracy` | PASS | yes | **exact** |
| `phase4-results/a37/results/short/postfix-parity-a37.json` | `postfix-parity-v1` | `workloads.short.accuracy` | PASS | yes | **exact** |
| `phase4-results/a37/results/long/postfix-parity-a37.json` | `postfix-parity-v1` | `workloads.long.accuracy` | PASS | yes | **exact** |

Predicates checked per fixture: `python.status == "PASS"`, `rust.status == "PASS"`,
`wrong_fraction_max == 0.0`, `known_divergences == []`, `python.decode_errors_total == 0`,
`rust.decode_errors_total == 0`, and no flat `accuracy.decode_errors_total`.
Re-aggregation read the five round docs `postfix-timing-{mac,a37}-{short,long}-r01..r05.json`
(each schema `postfix-timing-v1`, rounds 1–5 present) and compared
`run_repeats.aggregate(rounds)["workloads"][wl]["accuracy"]` to the committed block: equal for all
four (the evidence's `diff: {}` claim is accurate).

## Evidence-accuracy cross-check (why nothing was edited)

Every `checks[].observed` value recorded in `phase5-results/c14-phase4-schema-fixture.json` was
re-read from the live fixtures: **0 mismatches**; all four `round_docs` lists exist; recorded
`overall: PASS`, `cli_subcommand_check.verdict: PASS`, `has_aggregate_subcommand: false` all hold.
No concrete error was found in the c14 evidence, so per the task instruction it was left untouched.

## Provenance / hashes (2026-12-17T03:56Z)

| object | sha256 |
|---|---|
| `phase5-results/c14-phase4-schema-fixture.json` | `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb` |
| `memdio-rs/bench/run_repeats.py` (aggregate at L628; parser at L1648, no subparsers) | `771cd858bfc664bb98e4582da323f9f9089b865c0918051bce325f7753d1a97b` |
| `phase4-results/mac2/results/short/postfix-parity-mac.json` | `8c3ddcdff8f6e16d0a721eecee531bb07d6f251a6c67f766bdf6e7642023ccc5` |
| `phase4-results/mac2/results/long/postfix-parity-mac.json` | `dda42798da1331c84f8fb7dde319fed39f8a9c231b3d64305dbc57584ac66f40` |
| `phase4-results/a37/results/short/postfix-parity-a37.json` | `c1ff374a9706835c17e4def45dc85e7af9624bf90a0bce73d4f2e028b8262ee6` |
| `phase4-results/a37/results/long/postfix-parity-a37.json` | `150d596ec7da98aafd5522dd3a9e86808d01a68282c399459d4b8e67631922a0` |
| extracted **old** checklist block (reproduction input) | `7e9c7dfb919d559197ef8c70f4589abeaeb47d27e3dae8d3eaee7105c0f59153` |
| extracted **new** §7 command body | `/tmp/opencode/c14_new_cmd.sh` (50 lines, `uv run python` → `python3`) |

Working scripts and captures (outside the repository, not deliverables):
`/tmp/opencode/c14_check.py`, `/tmp/opencode/c14_checklist_cmd.sh` (old block verbatim),
`/tmp/opencode/c14_chk_out.txt` (old failure traceback, sha256
`65886d5269c550103dce8489f2b2e7fde718b11a8746ecbe1537be58b2adcd9a`),
`/tmp/opencode/c14_new_out.json` (revised §7 JSON, exit 0).

## Notes and residual gaps (not blocking)

- `phase5-results/c14-phase4-schema-fixture.json` records the CLI invocation as
  `python memdio-rs/bench/run_repeats.py --help`; in this environment `python` is absent (exit 127),
  so the literal string is not reproducible as written — `python3` reproduces it with exit 0. The
  recorded option list and `has_aggregate_subcommand: false` are nonetheless correct.
- The repaired checklist §7 was executed with `python3` instead of `uv run python` to avoid any
  environment/lockfile mutation; the script body is unchanged and it passes.
- The old checklist text is gone from `plans/work-p5-rerun-checklist-s23.md` (revised concurrently at
  03:55Z); the failure was reproduced from the block extracted earlier in this session, before that
  revision, whose hash is pinned above. Nothing in the repository was edited by this task.
- Unrelated pre-existing gap recorded elsewhere: the c14 evidence file does not carry the section-0
  evidence header; that is metadata-only and not a criterion failure.

## A. Durable, self-contained combined reproduction (CLI + fixtures)

Run from the repository root. The script below is embedded here so the check no
longer depends on an ephemeral `/tmp` file. Exact invocation used:

    cd /home/node/work/memdio
    PYTHONDONTWRITEBYTECODE=1 python3 - <<'PY' > /tmp/opencode/c14_repro_out.json
    <script body below>
    PY

Measured 2026-12-17: shell exit **0**, stderr empty (0 bytes), stdout JSON with
`"verdict": "PASS"`, `"failures": []`, `"exit_code": 0`. The same text saved as
`/tmp/opencode/c14_repro.py` has sha256
`03570d9f42c49c54dd8a23282b49ae7da8dd251dcc249e252f2400fbda3f49df`; its JSON
output has sha256 `62da509f1926e553cb94523104157f46edbe14e81509c8bcd74c31805867435c`.

Recorded step results inside that JSON:
- `cli_help`: exit 0.
- `cli_aggregate_rejected`: exit 2, stderr `run_repeats.py: error: unrecognized arguments: aggregate`.
- `cli_contract`: `missing []`, `unexpected []`, verdict PASS (exactly the ten
  documented options plus `--help`).
- four `fixture` steps (mac2 short/long, a37 short/long), 5 round docs each:
  all eight assertions true per fixture (the six predicates, flat-field absence,
  and `regenerated accuracy block == committed`).

```python
import glob, json, os, platform, subprocess, sys

ROOT = os.getcwd()
BENCH = "memdio-rs/bench/run_repeats.py"
FIXTURES = [
    ("phase4-results/mac2/results/short/postfix-parity-mac.json", "short", "postfix-timing-mac-short-r*.json"),
    ("phase4-results/mac2/results/long/postfix-parity-mac.json",  "long",  "postfix-timing-mac-long-r*.json"),
    ("phase4-results/a37/results/short/postfix-parity-a37.json",  "short", "postfix-timing-a37-short-r*.json"),
    ("phase4-results/a37/results/long/postfix-parity-a37.json",   "long",  "postfix-timing-a37-long-r*.json"),
]
REQUIRED_OPTS = {"--host", "--workload", "--rounds", "--seed", "--gate-dir",
                 "--workdir", "--attestation", "--out", "--dry-run", "--selftest"}
out = {"criterion": 14, "python": sys.version.split()[0], "executable": sys.executable,
       "host": platform.platform(), "cwd": ROOT, "steps": [], "failures": []}
def step(name, argv, **extra):
    r = subprocess.run(argv, capture_output=True, text=True)
    out["steps"].append({"name": name, "argv": argv, "exit": r.returncode,
                         "stdout_head": r.stdout[:400], "stderr_head": r.stderr[:400], **extra})
    return r

# CLI step 1: --help exits 0
r = step("cli_help", [sys.executable, BENCH, "--help"])
help_text = r.stdout + r.stderr
cli_fail = []
if r.returncode != 0: cli_fail.append("help exit != 0")
# CLI step 2: option contract
missing = sorted(o for o in REQUIRED_OPTS if o not in help_text)
unexpected = sorted({t for t in __import__("re").findall(r"--[a-z][a-z-]+", help_text)} - REQUIRED_OPTS - {"--help"})
if missing: cli_fail.append("missing options: %s" % missing)
if unexpected: cli_fail.append("unexpected options: %s" % unexpected)
# CLI step 3: 'aggregate' must not be a subcommand; invoking it must be rejected
r2 = step("cli_aggregate_rejected", [sys.executable, BENCH, "aggregate"])
if r2.returncode == 0: cli_fail.append("aggregate invocation accepted (exit 0)")
if "unrecognized arguments: aggregate" not in (r2.stdout + r2.stderr):
    cli_fail.append("aggregate rejection message not observed")
out["cli_contract"] = {"required_options": sorted(REQUIRED_OPTS), "missing": missing,
                       "unexpected": unexpected, "help_exit": r.returncode,
                       "aggregate_invocation_exit": r2.returncode,
                       "aggregate_invocation_stderr": r2.stderr.strip(),
                       "failures": cli_fail, "verdict": "PASS" if not cli_fail else "FAIL"}
if cli_fail: out["failures"].append({"step": "cli_contract", "detail": cli_fail})

# Fixture steps: six predicates + flat-field absence, plus independent re-aggregation
sys.path.insert(0, os.path.join(ROOT, "memdio-rs", "bench"))
import run_repeats
for path, wl, pat in FIXTURES:
    doc = json.load(open(path))
    acc = doc["workloads"][wl]["accuracy"]
    checks = {
        "accuracy.python.status == 'PASS'": acc["python"]["status"] == "PASS",
        "accuracy.rust.status == 'PASS'": acc["rust"]["status"] == "PASS",
        "accuracy.wrong_fraction_max == 0.0": acc["wrong_fraction_max"] == 0.0,
        "accuracy.known_divergences == []": acc["known_divergences"] == [],
        "accuracy.python.decode_errors_total == 0": acc["python"]["decode_errors_total"] == 0,
        "accuracy.rust.decode_errors_total == 0": acc["rust"]["decode_errors_total"] == 0,
        "no flat accuracy.decode_errors_total": "decode_errors_total" not in acc,
    }
    rounds = [json.load(open(p)) for p in sorted(glob.glob(os.path.join(os.path.dirname(path), pat)))]
    acc_regen = run_repeats.aggregate(rounds)["workloads"][wl]["accuracy"]
    checks["regenerated accuracy block == committed"] = acc_regen == acc
    bad = sorted(k for k, v in checks.items() if not v)
    out["steps"].append({"name": "fixture", "path": path, "workload": wl,
                         "round_docs": len(rounds), "checks": checks,
                         "verdict": "PASS" if not bad else "FAIL"})
    if bad: out["failures"].append({"path": path, "failed": bad})

out["verdict"] = "PASS" if not out["failures"] else "FAIL"
out["exit_code"] = 0 if not out["failures"] else 1
print(json.dumps(out, indent=2, sort_keys=True))
sys.exit(out["exit_code"])
```

## B. Checklist version verified and remaining command-contract caveat

- Checklist verified: `plans/work-p5-rerun-checklist-s23.md`, sha256
  `1b37e275efef3e66809a9cdc4e6a3510d51303f4caff62c8da0ae816b3a0acd7`
  (268 lines, mtime 2026-12-17 03:55:58Z). §7 is lines 164–228.
- Its §7 heredoc now asserts the fixture schema correctly and checks `--help`
  exit 0 plus absence of the word `aggregate`. It still does **not** assert the
  ten-option list nor that invoking `aggregate` is rejected. Those two checks
  exist only in §A of this report (see the recorded exits there). That is the
  remaining command-contract gap in the checklist. It is separate from the
  nested-path bug (row 5), which is fixed.
- Metadata caveat: when the §7 body runs under `python3`, the JSON `command` field
  still literally says `uv run python - <<'PY' ...` because it is a hard-coded
  label. The `executable` field (`/usr/bin/python3`) and `cli_contract.command`
  record the actual interpreter. Row 8 is the literal `uv run python` run
  (exit 0, `executable` = `.venv/bin/python`), row 9 the `python3` variant.
- Environment-specific, not a criterion failure: `python` is not on PATH here
  (exit 127), so the fixture's recorded invocation string
  `python memdio-rs/bench/run_repeats.py --help` is not literally reproducible
  on this host; `python3` is.
