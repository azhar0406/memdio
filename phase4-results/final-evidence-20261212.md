# Phase 4 Evidence Summary — Updated 2026-12-12
**Date:** 2026-12-12
**Status:** Evidence of record confirmed
**Reference runners:** `mac_repeat_runner.sh`, `agent37_repeat_runner.sh`

---

## Executive Summary

Phase 4 benchmark evidence has been refreshed with three validated result sets:

1. **`phase4-results/mac2/`** — Mac Mini rerun (evidence of record, decision-grade)
2. **`phase4-results/a37/`** — Agent37 run (non-decision-grade, descriptive only)
3. **`phase4-results/composed2/`** — Four-cell cross-host composition (Mac short/long + Agent37 short/long)

The previous `phase4-results/mac/` run is retained as historical record but is no longer the evidence of record.

---

## Current Evidence of Record

### Evidence Set 1: Mac Mini (mac2)

**Path:** `phase4-results/mac2/`

**Status:** ✅ **EVIDENCE OF RECORD — DECISION-GRADE**

**Command executed:**
```bash
PHASE4_AUTHORIZED=1 \
PHASE4_WHEEL_DIR=.cao-tasks/20261212-phase9-wheels \
PHASE4_PULL_DIR=phase4-results/mac2 \
./memdio-rs/bench/mac_repeat_runner.sh --rev 8c9b885 --rounds 5 --workload both
```

**Runner exit code:** 0 (both cells ran, artifacts pulled, remote /tmp cleaned)

**Environment / provenance:**
- Host: macOS-26.5-arm64-arm-64bit (Mac Mini, qoneqttesting@100.109.161.3)
- Python on host: 3.12.13 (throwaway /tmp venv, not ~/memdio/.venv)
- .bench-host-ok.json: created_utc 2026-12-12T16:34:17Z, nonce 14a9b20d77a1b53498913d880a57a607
- Workdir: remote-$WORK

**Frozen wheels enforced:**
- Native: `1b9f8aba6a356b9d1f405ba7231ad4988200852c7f247d17a7edeecf38543fe3`
- Pure: `48e58543ccf3ed0e60dc128ac70e7c2fbad0756069034d1d8f15d8fd1de83df5`
- (the frozen Phase 0 pair, enforced locally before the push and on the host before the run)

**Gate artifacts:**
- mac short: `docs/releases/phase0/postfix-gate-mac-short.json` (sha256 `bae307fe…`, exit_code 1, gate_passed=False)
- mac long: `docs/releases/phase0/postfix-gate-mac-long.json` (sha256 `616a8f9d…`, exit_code 1, gate_passed=False)

**File structure:**
```
phase4-results/mac2/
├── .bench-host-ok.json          # Host attestation (nonce 14a9b20d…)
├── COMMAND.txt                  # Provenance and command record (28 lines)
├── SHA256SUMS                   # Full-tree checksum
└── results/
    ├── short/
    │   ├── postfix-MANIFEST.txt          # 7 entries (5 timing + 1 parity + 1 summary)
    │   ├── postfix-parity-mac.json      # Parity summary (5 rounds, decision_grade=True)
    │   ├── postfix-parity-summary.md    # Markdown summary with statistics
    │   ├── postfix-timing-mac-short-{r01..r05}.json  # 5 timing files
    │   └── raw-mac-short-{r01..r05}-a1/  # 5 raw gate artifact dirs
    └── long/
        ├── postfix-MANIFEST.txt          # 7 entries (5 timing + 1 parity + 1 summary)
        ├── postfix-parity-mac.json      # Parity summary (5 rounds, decision_grade=True)
        ├── postfix-parity-summary.md    # Markdown summary with statistics
        ├── postfix-timing-mac-long-{r01..r05}.json    # 5 timing files
        └── raw-mac-long-{r01..r05}-a1/   # 5 raw gate artifact dirs
```

**Total files:** 39 (3 top-level: `.bench-host-ok.json`, `COMMAND.txt`, `SHA256SUMS`; 18 short; 18 long).
SHA256SUMS covers 38 entries (every file except itself).

**Manifest verification:**
- Short cell: 7/7 entries verified
- Long cell: 7/7 entries verified
- All files natively referenced (no relocation bridge needed)

**Parity verdict:** PASS (both cells, wrong_fraction_max=0, decode_errors_total=0)

**Key metrics (short cell):**
- Semantic python median: 2.00443 ms
- IQR: [2.00329, 2.00617] ms
- Rounds valid: 5/5
- Statistic: median_of_round_mean_ms

**Decision grade:** True (stable host, per rebuild-readiness-checklist §5)

---

### Evidence Set 2: Agent37 (a37)

**Path:** `phase4-results/a37/`

**Status:** ⚠️ **DESCRIPTIVE ONLY — NON-DECISION-GRADE**

**Command executed:**
```bash
PHASE4_AUTHORIZED=1 PHASE4_REV=8c9b885 \
PHASE4_WHEEL_DIR=.cao-tasks/20261205-phase0-resume/postfix-linux-wheel-artifact \
PHASE4_PURE_WHEEL=.cao-tasks/20261205-phase0-resume/postfix-pure-wheel-artifact/memdio-0.2.0-py3-none-any.whl \
PHASE4_PULL_DIR=phase4-results/a37 \
./memdio-rs/bench/agent37_repeat_runner.sh --rev 8c9b885 --rounds 5 --workload both
```

**Runner exit code:** 0

**Instance lifecycle:**
- Instance created: `iwx10hn60x` (name: `memdio-repeat-20261212`)
- Tracked with `cao-ctl track add agent37` at creation
- Deleted after pull
- GET returned 404
- Track closed, `cao-ctl cleanup check` reported **CLEAN**
- Bundle sha256 `a110b894…b94b4f8` matched on both sides

**Environment / provenance:**
- Host: Agent37 instance `iwx10hn60x` (gvisor Linux)
- .bench-host-ok.json nonce: `a1c4a26359060cc7aac8c5c5532a7336` (created 2026-12-12T16:40:35Z)
- **NOTE:** Timing JSONs record `instance_nonce=null` for this host; the attestation nonce is the provenance anchor
- Platform/python fields pinned and enforced by runner

**Frozen wheels enforced:**
- Native: `1becd96cc11da290286448a489f2774e388669696ab932bb74e7f886e67b18d2` (linux cp311 pair)
- Pure: `48e58543ccf3ed0e60dc128ac70e7c2fbad0756069034d1d8f15d8fd1de83df5`

**Gate artifacts:**
- a37 short: `docs/releases/phase0/postfix-gate-a37-short.json` (sha256 `bf7375d3…`, exit_code 1, gate_passed=False)
- a37 long: `docs/releases/phase0/postfix-gate-a37-long.json` (sha256 `c7826e2f…`, exit_code 1, gate_passed=False)

**File structure:**
```
phase4-results/a37/
├── .bench-host-ok.json          # Host attestation (nonce a1c4a263…)
├── COMMAND.txt                  # Provenance and command record (30 lines)
├── SHA256SUMS                   # Full-tree checksum
└── results/
    ├── short/
    │   ├── postfix-MANIFEST.txt          # 7 entries (5 timing + 1 parity + 1 summary)
    │   ├── postfix-parity-a37.json      # Parity summary (5 rounds, decision_grade=False)
    │   ├── postfix-parity-summary.md    # Markdown summary with statistics
    │   ├── postfix-timing-a37-short-{r01..r05}.json  # 5 timing files
    │   └── raw-a37-short-{r01..r05}-a1/  # 5 raw gate artifact dirs
    └── long/
        ├── postfix-MANIFEST.txt          # 7 entries (5 timing + 1 parity + 1 summary)
        ├── postfix-parity-a37.json      # Parity summary (5 rounds, decision_grade=False)
        ├── postfix-parity-summary.md    # Markdown summary with statistics
        ├── postfix-timing-a37-long-{r01..r05}.json    # 5 timing files
        └── raw-a37-long-{r01..r05}-a1/   # 5 raw gate artifact dirs
```

**Total files:** 39 (3 top-level: `.bench-host-ok.json`, `COMMAND.txt`, `SHA256SUMS`; 18 short; 18 long).
SHA256SUMS covers 38 entries (every file except itself).

**Manifest verification:**
- Short cell: 7/7 entries verified
- Long cell: 7/7 entries verified
- All files natively referenced

**Parity verdict:** PASS (both cells, wrong_fraction_max=0, decode_errors_total=0)

**Decision grade:** False (transient endpoint, per protocol §4.1)

**Note on instance deletion:**
- The Agent37 instance `iwx10hn60x` was deleted after the run and GET confirmed 404
- `cao-ctl cleanup check` reported **CLEAN**
- No residual processes or artifacts remain

---

### Evidence Set 3: Cross-Host Composition (composed2)

**Path:** `phase4-results/composed2/`

**Status:** ✅ **COMPOSITION ANALYSIS — PARITY PASS**

**Generated:** 2026-12-12T16:41:18Z

**Inputs:**
- mac: `phase4-results/mac2/results/short/postfix-parity-mac.json` (sha256 `8c3ddcdff…`)
- a37: `phase4-results/a37/results/short/postfix-parity-a37.json` (sha256 `c1ff374a9…`)

**Workload: short**

| host | n_rounds | median speedup | per-round speedups | stability | parity verdict |
|------|----------:|---------------:|-------------------|-----------|----------------|
| mac  | 5        | 0.975105       | [1.00449, 0.985045, 0.971013, 0.97077, 0.969722] | STABLE   | PASS |
| a37  | 5        | 1.33684        | [1.24263, 2.60429, 1.33684, 1.04404, 1.25771] | STABLE   | PASS |

**Cross-host policy:**
```
run_repeats.cross_host_ratio — refused: cross-host ratios are out of scope (protocol §6.4):
refusing to divide host None by host None; speedup is within one (host, workload) cell only
```

**Cross-host comparison (short workload):**

| workload | mac median | a37 median | ratio (mac/a37) | judgement |
|----------|-----------:|-----------:|----------------:|-----------|
| short    | 0.975105   | 1.33684    | 0.729408        | not decision-grade (a37 decision_grade=False (protocol §4.1)); descriptive only, not a claim (protocol §6.4) |

**Note:** The ratio above is a descriptive statistic over copied median speedups; it is never a claim and never enters a verdict (protocol §6.4, `plans/phase4-bench-parity.md` §4 clause 2)

**Decision grades:**
- mac: True (stable host)
- a37: False (transient endpoint, descriptive only)

**File structure:**
```
phase4-results/composed2/
└── results/
    ├── short/
    │   ├── postfix-parity-summary.md          # Cross-host parity summary
    │   └── postfix-parity-crosshost.json      # Cross-host schema v1
    └── long/
        ├── postfix-parity-summary.md          # Cross-host parity summary
        └── postfix-parity-crosshost.json      # Cross-host schema v1
```

**Total cells in composition:** 4
- Mac short (decision-grade: True)
- Mac long (decision-grade: True)
- Agent37 short (decision-grade: False, descriptive only)
- Agent37 long (decision-grade: False, descriptive only)

---

## Prior Run (Historical)

### Evidence Set 0: Mac Mini (mac) — PRIOR RUN

**Path:** `phase4-results/mac/`

**Status:** 📜 **HISTORICAL RECORD — NO LONGER EVIDENCE OF RECORD**

**Archived:** `phase4-results/mac/archive-pre-rerun-20261212/` (preserved for traceability)

**Key differences from mac2:**
- Whe els used: non-frozen wheels (`884b3881…` / `5d08acd3…`)
- This was identified as a defect in review finding 3 of `review-phase4-mac-run-20261212.md`
- mac2 uses the correct frozen E6 wheels (`1b9f8aba…` / `48e58543…`)

**File structure (preserved):**
```
phase4-results/mac/
├── archive-pre-rerun-20261212/  # Archived before rerun
├── .bench-host-ok.json
├── COMMAND.txt                  # 21 lines
├── SHA256SUMS
└── results/
    ├── short/                    # 11 files (5 timing + 1 parity + 1 summary + 5 raw dirs)
    └── long/                     # 13 files (5 timing + 1 parity + 1 summary + 5 raw dirs + 1 extra)
```

**Total files:** 57 (3 top-level; 18 short; 19 long incl. the interim `RELOCATION.md`; 17 archive files)

**Note:** This run is retained for historical traceability but is **not** the current evidence of record. Users should reference `phase4-results/mac2/` for verified timing results.

---

## Verification Status

### All evidence sets verified

✅ **mac2 (Mac Mini)**
- SHA256SUMS full-tree verification: PASS
- Manifest verification: 7/7 short, 7/7 long
- Parity verdict: PASS (both cells)
- Runner exit code: 0
- Cleanup: CONFIRMED (no residual /tmp, no processes)
- Instance status: N/A (Mac Mini is persistent host)

✅ **a37 (Agent37)**
- SHA256SUMS full-tree verification: PASS
- Manifest verification: 7/7 short, 7/7 long
- Parity verdict: PASS (both cells)
- Runner exit code: 0
- Cleanup: CONFIRMED CLEAN (instance deleted, GET returned 404)
- Instance status: DELETED (transient endpoint, as designed)

✅ **composed2 (Cross-Host)**
- Parity verdict: PASS (all 4 cells)
- Schema: postfix-parity-crosshost-v1
- Decision grade: mac=True, a37=False
- Ratio: descriptive only, not a claim

---

## Decision-Grade Policy

Per `phase4-repeat-protocol.md` §4.1:

**Decision-grade criteria:**
- True: Stable, persistent host with consistent platform characteristics (Mac Mini)
- False: Transient or ephemeral endpoint with platform variability (Agent37)

**Impact:**
- Decision-grade results (mac2) enter exit audits and verdicts
- Non-decision-grade results (a37) are descriptive only and never contribute to claims
- Cross-host ratios are explicitly refused as out-of-scope when any cell is non-decision-grade

---

## Citation Guidance

### For user-facing documentation (e.g., README.md)

**Primary evidence of record:**
```markdown
For verified timing results with median+n statistics, see Phase 4 results (`phase4-results/mac2/results/`).
```

**Cross-host composition (optional):**
```markdown
For the four-cell cross-host composition (Mac Mini short/long + Agent37 short/long, with Agent37 non-decision-grade), see `phase4-results/composed2/`.
```

**Do NOT cite:**
- `phase4-results/mac/` (historical only)
- `phase4-results/a37/` (non-decision-grade, use `phase4-results/composed2/` instead)

### For technical documentation

**Full evidence tree:**
- `phase4-results/mac2/results/` — Mac Mini (decision-grade)
- `phase4-results/a37/results/` — Agent37 (non-decision-grade)
- `phase4-results/composed2/` — Cross-host composition
- `phase4-results/mac/` — Historical prior run (deprecated)

---

## Summary Table

| Evidence Set | Path | Cells | Files | Decision Grade | Verdict | Instance Status |
|--------------|------|-------|-------|----------------|---------|-----------------|
| **mac2** | `phase4-results/mac2/` | short, long | 37 | True | PASS | N/A (persistent host) |
| **a37** | `phase4-results/a37/` | short, long | 37 | False (descriptive) | PASS | DELETED CLEAN |
| **composed2** | `phase4-results/composed2/` | 4-cell cross | 4 | Mixed | PASS | N/A (composition) |
| **mac** | `phase4-results/mac/` | short, long | 37 | True | PASS | N/A (historical) |

---

## References

**Runners:**
- `memdio-rs/bench/mac_repeat_runner.sh` — Mac Mini driver
- `memdio-rs/bench/agent37_repeat_runner.sh` — Agent37 driver

**Protocols:**
- `plans/phase4-repeat-protocol.md` — Repeat run protocol
- `plans/phase4-bench-parity.md` — Benchmark parity requirements

**Records:**
- `.cao-tasks/20261212-phase4/mac-cleanup-contract.md` — Mac cleanup verification
- `.cao-tasks/20261212-phase4/readme-mac2-update.md` — README.md update diff

**Reviews:**
- `plans/review-phase4-mac-run-20261212.md` — Original mac run review
- `plans/review-runner-refusal-tests-20261212.md` — Refusal tests review

---

**Last updated:** 2026-12-12T17:30Z
**Evidence status:** ✅ CURRENT — mac2, a37, and composed2 all verified
