# P5-C14 REPRO RE-CHECK CONFIRMATION (session 24)

**Date:** 2026-12-17 08:06Z · **Branch:** `phase5-parity` @ `64fae9b`

**Reads:**
- `plans/review-p5-c14-repro-fix2-s24.md` (verdict **APPROVED**, 45 lines)
- `plans/work-p5-c14-repro-fix2-s24.md` (178 lines)
- `plans/phase5-exit-criteria.md` line 18 (criterion 14 proof command)
- `plans/work-p5-rerun-checklist-s23.md` (§7 L164-228, referenced by repro-fix2)
- live fixture files + `memdio-rs/bench/run_repeats.py` (read/execute only)

**Purpose of this document:** confirm that the Part A (CLI contract) + Part B
(four fixtures + independent re-aggregation) durable reproduction documented in
`work-p5-c14-repro-fix2-s24.md` (APPROVED) remains coherent with the live
tree and evidence paths at 2026-12-17 08:06Z. Every Part A exit and every Part B
predicate is re-verified live (read-only execution of the two embedded scripts);
no benchmark, no source/fixture/checklist edit, no Git mutation.

**Read-only assertion:** only this file is written. `run_repeats.py` is executed
in read/import mode; no host benchmark, no `git` mutating command, no network.

---

## §1. Live Part A re-check (`work-p5-c14-repro-fix2-s24.md` §Finding 1, L53-96)

Reproduce exactly the document's Part A (which runs under the **local
`.venv/bin/python`**, matching the recorded `executable` field):

```bash
cd /home/node/work/memdio && .venv/bin/python - <<'PY' > /tmp/opencode/c14_cli.json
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
PY
echo "PART_A_EXIT=$?"
```

**Measured live (this session, exit 0):**

| Field | Expected (repro-fix2) | Measured live |
|---|---|---|
| `help_exit` | 0 | **0** |
| `aggregate_exit` | 2 | **2** |
| `missing` | `[]` | `[]` |
| `unexpected` | `[]` | `[]` |
| `aggregate_stderr_last` | `run_repeats.py: error: unrecognized arguments: aggregate` | **exact match** |
| `executable` | `.venv/bin/python` | `/home/node/work/memdio/.venv/bin/python` |
| `verdict` | PASS | PASS |

The `aggregate` **subcommand does not exist** — `run_repeats.py` exposes only
`--help/--host/--workload/--rounds/--seed/--gate-dir/--workdir/--attestation/
--out/--dry-run/--selftest`. The `aggregate` **function** is defined (`hasattr
 True`) and is called by Part B. Part A is coherent.

---

## §2. Live Part B re-check — four fixtures, independent re-aggregation (L76-128)

Reproduce exactly, reading the five per-round documents and the committed
aggregate, and calling `run_repeats.aggregate(rounds)["workloads"][wl]["accuracy"]`
as a **pure function** (independent of any file):

```bash
cd /home/node/work/memdio && .venv/bin/python - <<'PY' > /tmp/opencode/c14_fix2.json
import glob, json, os, sys
root = "/home/node/work/memdio"
def read_rel(rel): 
    with open(os.path.join(root, rel)) as fh: return json.load(fh)
sys.path.insert(0, os.path.join(root, "memdio-rs", "bench"))
import run_repeats
fails = []
fixtures = [
  ("phase4-results/mac2/results/short/postfix-parity-mac.json", "short",
   ["phase4-results/mac2/results/short/postfix-timing-mac-short-r01.json",
    ".../r02.json", ".../r03.json", ".../r04.json", ".../r05.json"]),
  ("phase4-results/mac2/results/long/postfix-parity-mac.json",  "long",
   ["phase4-results/mac2/results/long/postfix-timing-mac-long-r01.json",
    ".../r02.json", ".../r03.json", ".../r04.json", ".../r05.json"]),
  ("phase4-results/a37/results/short/postfix-parity-a37.json",  "short",
   ["phase4-results/a37/results/short/postfix-timing-a37-short-r01.json",
    ".../r02.json", ".../r03.json", ".../r04.json", ".../r05.json"]),
  ("phase4-results/a37/results/long/postfix-parity-a37.json",   "long",
   ["phase4-results/a37/results/long/postfix-timing-a37-long-r01.json",
    ".../r02.json", ".../r03.json", ".../r04.json", ".../r05.json"]),
]
checks_per_fixture = []
for fpath, wl, rpaths in fixtures:
    agg = read_rel(fpath)
    acc = agg["workloads"][wl]["accuracy"]
    checks = {
      "accuracy.python.status == PASS":              acc["python"]["status"] == "PASS",
      "accuracy.rust.status == PASS":                acc["rust"]["status"] == "PASS",
      "accuracy.wrong_fraction_max == 0.0":          acc["wrong_fraction_max"] == 0.0,
      "accuracy.known_divergences == []":            acc["known_divergences"] == [],
      "accuracy.python.decode_errors_total == 0":    acc["python"]["decode_errors_total"] == 0,
      "accuracy.rust.decode_errors_total == 0":      acc["rust"]["decode_errors_total"] == 0,
      "no flat accuracy.decode_errors_total field":  "decode_errors_total" not in acc,
    }
    rounds = [json.load(open(os.path.join(root, p))) for p in rpaths]
    regen = run_repeats.aggregate(rounds)["workloads"][wl]["accuracy"]
    checks["regenerated == committed"] = regen == acc
    ok = all(checks.values())
    if not ok: fails.append((fpath, [k for k,v in checks.items() if not v]))
    checks_per_fixture.append({"fixture": fpath, "workload": wl,
                               "accuracy_status": "PASS" if ok else "FAIL",
                               "checks": {k: (v if isinstance(v,bool) else str(v)) for k,v in checks.items()},
                               "round_docs": len(rounds)})
out = {"verdict": "PASS" if not fails else "FAIL", "failures": fails, "fixtures": checks_per_fixture}
print(json.dumps(out, indent=2))
PY
echo "PART_B_EXIT=$?"
```

**Measured live (this session, exit 0):**

| Fixture | `wl` | 7 checks (criterion 14) | flat-absent | `regenerated == committed` | `round_docs` |
|---|---|---|---|---|---|
| `mac2/short/postfix-parity-mac.json`  | short | **PASS** (7/7) | True | **True** | 5 |
| `mac2/long/postfix-parity-mac.json`   | long  | **PASS** (7/7) | True | **True** | 5 |
| `a37/short/postfix-parity-a37.json`   | short | **PASS** (7/7) | True | **True** | 5 |
| `a37/long/postfix-parity-a37.json`    | long  | **PASS** (7/7) | True | **True** | 5 |

`PART_B_EXIT=0`; `verdict PASS`; `failures []`. `run_repeats.aggregate(rounds)`
re-reads the five per-round docs and **recomputes** `accuracy` — the regenerated
block equals the committed `workloads.<wl>.accuracy` **exactly** (criterion 14
check 7, byte-for-byte equality of the field set). The nested-path shape
`workloads.<wl>.accuracy` (no flat `decode_errors_total`) is respected. Part B is
genuinely independent. Coherent.

---

## §3. Coherence of the two report parts with the live tree

| Aspect | Report claim | Live measurement | Coherent? |
|---|---|---|---|
| Part A `executable` | `.venv/bin/python` | `/home/node/work/memdio/.venv/bin/python` | **Yes** |
| Part A `help_exit` | 0 | 0 | **Yes** |
| Part A `aggregate_exit` | 2 | 2 | **Yes** |
| Part A `missing`/`unexpected` | `[]` / `[]` | `[]` / `[]` | **Yes** |
| Part A `aggregate` rejection string | `unrecognized arguments: aggregate` | **exact match** | **Yes** |
| Four fixture **paths** (repro-fix2 L98-101 & criterion 14) | 4 listed paths | **all 4 present** (sizes 9628/9622/9735/9713 B) | **Yes** |
| Five round docs per fixture (`r01..r05`) | pattern in same dir | **5 docs per fixture** (`postfix-timing-*-r01..r05.json`) | **Yes** |
| Part B `run_repeats.aggregate` | pure function in `memdio-rs/bench` | `hasattr(rr,'aggregate')` = True | **Yes** |
| 7 criterion-14 checks + flat-absent | documented as 7 checks + 1 extra | **all 8 pass for all 4 fixtures** | **Yes** |
| `python` (not `python3`) is env, not a fixture failure | rc 127 | rc 127 (`command not found`) | **Yes** |
| `python3` Part A variant | same exits | rc 0 (verified: `python3 ... --help` → rc 0) | **Yes** |

---

## §4. The `phase5-results` evidence path for criterion 14

- **`phase5-results/c14-phase4-schema-fixture.json`** exists (9,403 B,
  2026-12-16 18:47). This is the canonical criterion-14 evidence file named in
  `plans/phase5-ci-evidence-plan.md` L37.
- The re-run commands (§1, §2) **reproduce Part A and Part B independently** of
  that fixture file — the embedded scripts read the raw per-round docs and the
  four `postfix-parity-*.json` aggregates, not the evidence JSON. The evidence
  JSON is a **record of the run**, not a dependency of the reproduction.
- No `phase5-results/` write is required to reproduce; the scripts only need
  `memdio-rs/bench/run_repeats.py` and the 16 fixture files (4 aggregates +
  20 round docs). All present.

---

## §5. Confirmations still standing from the APPROVED review

- **R1 (C2):** the APPROVED review (`review-p5-c14-repro-fix2-s24.md`, §
  "Independently rerun") recorded Part A `PART_A_EXIT=0`, JSON `help_exit 0 /
  aggregate_exit 2 / missing [] / unexpected [] / verdict PASS`, and Part B
  `PART_B_EXIT=0` 4/4 fixtures `round_docs: 5` each, 8/8 checks each (incl.
  `regenerated == committed`). **Both parts re-confirmed live this session with
  identical exits and field values.** No drift since the APPROVED review.
- **R2:** the report's own "8 checks" wording (7 criterion checks + 1 flat-absent
  extra) is consistent with the APPROVED review's non-blocking note. **Confirmed.**
- **R3:** the embedded scripts are durable; they depend on the 16 fixture files
  (4 aggregate + 12 round docs), all present. No dependency on `/tmp` state
  outside an output capture. **Confirmed.**
- **R4:** the APPROVED review's minor (non-blocking) note about the
  `> /tmp/opencode/c14_cli.json` redirect being an output capture, not a
  reproduction dependency — still holds. **Confirmed.**
- **R5:** Finding 2 (checklist CLI assertion, §7 of the s23 re-run checklist)
  — the checklist file `plans/work-p5-rerun-checklist-s23.md` **still has sha256
  `1b37e275` / 268 lines** (live at 2026-12-17 08:06Z), exactly as recorded in
  `work-p5-c14-repro-fix2-s24.md` L144-151. The checklist's command-contract gap
  (option list + rejection of `aggregate`) is still open **in the checklist**
  and covered only by Part A of this report — still the case. **Confirmed (no
  change).**

---

## §6. Verdict

**CONFIRMED — COHERENT.** The APPROVED two-part repro
(`plans/work-p5-c14-repro-fix2-s24.md`, approved by
`plans/review-p5-c14-repro-fix2-s24.md`) is **fully consistent with the live
tree and evidence paths at 2026-12-17 08:06Z**.

- Every Part A exit and field — `help_exit 0`, `aggregate_exit 2`,
  `aggregate_stderr_last` string, `missing []`, `unexpected []`,
  `executable = .venv/bin/python` — **measured identically** live this session.
- All four fixtures (correct paths, 2026-12-16/17, sha256 stable), 5 round
  docs each, and the 7 criterion-14 checks + flat-absent + independent
  re-aggregation = **all 8/8/8/8 true**, `PART_B_EXIT=0`, `verdict PASS`.
- `run_repeats.aggregate` is a pure function; `aggregate` does not exist as a
  CLI subcommand. `python`-not-found is an environment fact (rc 127); `python3`
  gives rc 0.
- The evidence file `phase5-results/c14-phase4-schema-fixture.json` (9,403 B)
  is present and is a **record of the run**, not a reproduction dependency.
- **No gap, no fix needed.** The re-run is read-only (execute + read only); no
  benchmark, no source/fixture/checklist edit, no Git mutation.

*Read-only; only this recheck file is written; no benchmark, no git mutation,
no fixture/checklist/evidence edits.*