# P5 — Evidence header remediation plan (s24)

**CAPTURE:** 2026-12-17 09:51Z · HEAD `2205f8c` · **Mode:** read-only. Only this file was
written. No evidence, source, plan, config, or Git file was touched.

**Input:** `plans/work-p5-evidence-header-audit-final-s24.md` (capture 09:42–09:44Z, HEAD
`a10cb34`), which defines the six-field standard — **command, tool version, host, UTC timestamp,
exit code, snapshot id/hash** — and classifies all 30 top-level `phase5-results/*.txt`+`*.json`
files.

**Purpose:** for every nonconforming file, list the exact missing/incorrect header fields and give
the **minimal** read-only remediation steps, with the regeneration command where known. This is a
*plan*, not an execution: it records what an authorized write task must do. No evidence file is
edited here.

---

## 1. Remediation principle

Two constraints shape every step:

1. **Frozen evidence is not edited.** The repo forward-fix rule (and the audit's own conclusion,
   "remediation would be a rerun/header amendment under a separate authorized task") means the
   minimal conforming fix is to **re-run the capture to a new companion file** that carries all six
   fields, and leave the original byte-exact. A header is never patched in place.
2. **The missing field must be genuinely reproducible.** For grep/script criteria (C9, C10, C11,
   C15) the command is read-only and the result is stable, so a re-run is the minimal fix and the
   snapshot reference is the only new field needed. For build/gate criteria (C4, C8, C12, C14) the
   re-run is heavier and the snapshot reference is bound to the *current* source freeze.

**Snapshot identity to bind to** (the two frozen trees, from their manifests):
- `p5-stable-s24-20261217T043400Z-07a76158` — `source-snapshot-s24/`, manifest sha256 `dbaf5a1d…`
- `p5-final-s24-20261217T075112Z-faa149c6` — `source-snapshot-final-s24/`, manifest sha256
  `b3944c7e…`

A re-run captured **after** the final freeze should cite `p5-final-s24-…` (and its manifest
`b3944c7e…`), because that is the newest freeze the evidence can be attributed to. A re-run
captured at an unfrozen working tree must instead record `git rev-parse HEAD` + the dirty-state
note (as the C12 loop already does) and is flagged as **provenance-limited**, not frozen-attributable.

**Header shape** to emit (all six fields, one block):
```
# criterion: <n>  evidence: <new-companion-file>
# command (verbatim, env prefixes included): <cmd>
# tool: <python/pytest/grep/rustc/cargo + version>
# host: <Debian GNU/Linux 12 (bookworm)> / <uname -a>
# utc: <YYYY-MM-DDTHH:MM:SSZ>
# exit: <n> (<meaning>)
# snapshot_id: p5-final-s24-20261217T075112Z-faa149c6
# manifest_sha256: b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808
```

---

## 2. Nonconforming files — exact missing fields (current acceptance set)

From the audit matrix (audit §3 rows 10, 11, 15, 16, 17, 18, 19, 20, 22, 23). Legend: the field the
file lacks is the remediation target.

| File | Criterion | Exact missing / weak fields | Present |
|---|:---:|---|---|
| `c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | 4 | **snapshot id/hash** — and *no `HEAD`/commit and no source identity at all* | cmd, tool (pytest 9.2.0 / Py 3.11.2), host, UTC, exit |
| `c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | 4 | **snapshot id/hash** — and *no `HEAD`/commit and no source identity at all* | cmd, tool, host, UTC, exit |
| `c8-red-leg-scratch-venv.txt` | 8 | **snapshot id/hash** — records `HEAD 64fae9b` + per-file source hashes (weaker than a snapshot identity) | cmd, tool, host, UTC, exit (body) |
| `c8-native-green-run.txt` | 8 | **tool version + host + snapshot id/hash** (three fields; header has `#CMD`, `#UTC`, `# exit` only) | cmd, UTC, exit (footer) |
| `c9-no-tolerance-grep.txt` | 9 | **snapshot id/hash** (UTC 2026-12-16T18:45Z predates the 04:34Z freeze; no snapshot ref) | cmd, tool, host, UTC, exit |
| `c10-no-pymc-grep.txt` | 10 | **snapshot id/hash** (same 18:45Z UTC; no snapshot ref) | cmd, tool, host, UTC, exit |
| `c11-no-conditional-ecc-grep.txt` | 11 | **snapshot id/hash** (same 18:45Z UTC; no snapshot ref) | cmd, tool, host, UTC, exit |
| `c12-rust-verification-loop.txt` | 12 | **snapshot id/hash** — carries `Cargo.lock` sha256 `d424815f…` + `HEAD 64fae9b` (weaker than a snapshot identity) | cmd, tool, host, UTC, exit |
| `c14-phase4-schema-fixture.json` | 14 | **tool + host + UTC + exit + snapshot id/hash** (five fields; only an `invocation` string + structured verdicts) | cmd (invocation `python memdio-rs/bench/run_repeats.py --help`) |
| `c15-parity-doc-set-equality.txt` | 15 | **snapshot id/hash** (same 18:45Z UTC; no snapshot ref) | cmd, tool, host, UTC, exit |

**Not promoted / out of remediation scope** (audit §4.4, §5, §6.6):
- Historical pre-freeze/superseded: `c1-goldens-check.txt`, `c2-byte_parity-ubuntu.txt`,
  `c3-native-python-byte-parity.txt`, `c12-…-pre-toolchain-fix-s24.txt` — snapshot field missing is
  *expected*; do not cite as current acceptance evidence. **No remediation** (a re-run would just
  duplicate the already-conforming final-s24/s24 files).
- Stale raw C12 logs: `c12-raw-{clippy,extra,fmt,machete-deny,test,versions}.txt` — superseded by
  `c12-rust-verification-loop.txt`; **not** acceptance evidence. **No remediation.**
- `source-snapshot-s24-provenance-amendment-01.json` — support artifact, not run evidence. **N/A.**
- **C13** (`c13-parity-ci-run.json`) — **absent** (CI-only; needs `gh run view --json jobs` on a host
  with GitHub access). Not a header gap; it is a missing capture. Tracked separately, out of scope
  for this plan.
- **C16** (`c16-divergence-review.md`) — a manual Markdown review, not a `*.txt`/`*.json` run
  record; PENDING. Out of this extension's scope.

---

## 3. Minimal remediation steps (per current file)

Each step = re-run to a **new companion file** with the six-field header (§1 shape), then leave the
original byte-exact. Order is by least-cost first.

### 3.1 Read-only greps (cheapest; result is stable and deterministic)

These four need **only** the snapshot field added. Re-run the exact command now (all read-only) and
write a new companion file that adds `# snapshot_id` + `# manifest_sha256` to the existing header.
No code, no build, no network.

| companion file | criterion | gate |
|---|:---:|---|
| `c9-no-tolerance-grep-final-s24.txt` | 9 | inverted grep exits 0 (no tolerance pattern) |
| `c10-no-pymc-grep-final-s24.txt` | 10 | inverted pipeline exits 0 (no `_PyMC` framing) |
| `c11-no-conditional-ecc-grep-final-s24.txt` | 11 | inverted grep exits 0 (no `except ImportError`) |
| `c15-parity-doc-set-equality-final-s24.txt` | 15 | set-equality PASS + forbidden-wording grep exits 1 (no match) |

Verbatim regeneration commands (run from `/home/node/work/memdio`; env prefixes included; exactly
as in the current headers' line 2, with the snapshot block appended on capture):

```bash
# C9 — scope: tests/test_rust_dsp_cross_language.py is OUT of scope (decisions.md 2026-12-13)
! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' \
    tests/test_*parity*.py tests/test_codec_parity_matrix.py \
    tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs

# C10
! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'

# C11
! grep -n 'except ImportError' memdio/core/encoder.py

# C15 (command 1: set equality)
.venv/bin/python -c "
import re, glob, fnmatch
from pathlib import Path
listed = set(re.findall(r'tests/test_[A-Za-z0-9_]+\.py', Path('PARITY.md').read_text()))
actual = set(glob.glob('tests/test_*parity*.py'))
listed_parity = {f for f in listed if fnmatch.fnmatch(f, 'tests/test_*parity*.py')}
assert not (actual - listed) and not (listed_parity - actual), 'SET EQUALITY: FAIL'
print('SET EQUALITY: PASS')
"
# C15 (command 2: forbidden wording; expect exit 1 = no match)
grep -niE 'approximate[[:space:]]+parity' PARITY.md
```

**Minimal step (each):** run the command → capture exit + UTC + `uname`/`/etc/os-release` → append
`# snapshot_id: p5-final-s24-…` + `# manifest_sha256: b3944c7e…` → verify original file unchanged.
**Gate:** the inverted greps must still exit 0 (no match) and the c15 set-equality must still be
PASS; if any flips, the companion records the new result and the criterion re-opens (do not force
the old verdict).

### 3.2 C4 codec matrix (needs a snapshot ref + a `HEAD`; result is re-runnable locally)

Two companions (one per env leg). These already carry cmd/tool/host/UTC/exit; add the snapshot + a
`git rev-parse HEAD` line so the run is attributable.

| companion file | regeneration command |
|---|---|
| `c4-codec-matrix-local-debian-py3.11-USE_RUST0-final-s24.txt` | `MEMDIO_USE_RUST=0 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py` |
| `c4-codec-matrix-local-debian-py3.11-USE_RUST1-final-s24.txt` | `MEMDIO_USE_RUST=1 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py` |

**Minimal step:** run both legs → capture the 12-pass result + exit + UTC + `uname` → add
`# snapshot_id` + `# manifest_sha256` + `# HEAD <git rev-parse HEAD>`. This also closes the audit's
"strongest defect" (no `HEAD`, no source identity). **Gate:** 12 passed / 0 failed on both legs.

### 3.3 C8 red leg + green control

| companion file | regeneration command |
|---|---|
| `c8-red-leg-scratch-venv-final-s24.txt` | set up scratch venv `python3 -m venv --clear /tmp/… && pip install -q pytest numpy reedsolo`, then red leg `MEMDIO_PARITY_REQUIRE=1 /tmp/…/bin/python -m pytest -q tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5` (expect exit **1**), whole file (expect exit **1**), negative control flag-unset (expect exit 0 / skip), paired green `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py` (expect exit 0 / 11 passed). Add `# snapshot_id` + `# manifest_sha256`. |
| `c8-native-green-run-final-s24.txt` | `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py tests/test_codec_determinism.py tests/test_codec_parity_matrix.py tests/test_loader_pipeline_parity.py tests/test_rust_dsp_cross_language.py`. The original header lacks **tool + host + snapshot**; the new one must record `# tool: python/pytest <ver>`, `# host: <uname>`, `# snapshot_id`, `# manifest_sha256`. |

**Minimal step:** re-run the scratch-venv red leg (native extension must be **absent** in that venv
for the red leg to be valid) and the green control on `.venv` (native present) → add the missing
fields. **Gate:** red leg exits 1 (nonzero, as required), negative control exits 0, green control
81 passed / exit 0. The red leg depends on a scratch venv, so it is not trivially re-runnable
read-only; it is scheduled, not executed, here.

### 3.4 C12 rust verification loop (needs a snapshot ref; heaviest re-run)

| companion file | regeneration command |
|---|---|
| `c12-rust-verification-loop-final-s24.txt` | in `memdio-rs/`, on the pinned `1.85.0` toolchain: `cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test --locked && cargo machete && cargo deny check`. The original already records `HEAD 64fae9b` + `Cargo.lock` sha256 `d424815f…`; the new one adds `# snapshot_id` + `# manifest_sha256` (or, if the working tree is unfrozen at re-run, a `# HEAD <sha> + dirty-state note` and a `provenance-limited` flag). |

**Minimal step:** re-run the five-step loop on the current pinned toolchain → capture all five exit
codes + UTC + `uname` → add the snapshot identity. **Gate:** all five exit 0 (cargo-deny may emit
the 3 known non-fatal license-not-encountered warnings — record them, do not treat as failure).
**Note:** the current loop was refreshed at 07:46Z on a dirty worktree (MSRV pin + lock + test
source edits); a *frozen-attributable* C12 needs a re-run after those edits are committed and the
working tree matches a snapshot. Until then the strongest honest fix is a `provenance-limited`
companion that still adds the `HEAD` + snapshot cross-reference.

### 3.5 C14 Phase-4 schema fixture (JSON: add a companion six-field header)

The `c14-phase4-schema-fixture.json` is a structured check result (5 top-level keys,
`overall: PASS`), not a text header. Minimal fix: **do not edit the JSON**; add a companion text
file `c14-phase4-schema-fixture-final-s24.txt` carrying the six fields plus a pointer to the JSON.

| companion file | regeneration command |
|---|---|
| `c14-phase4-schema-fixture-final-s24.txt` | (a) CLI check: `python memdio-rs/bench/run_repeats.py --help` → assert no `aggregate` subcommand, options `--host --workload --rounds --seed --gate-dir --workdir --attestation --out --dry-run --selftest` only (this is the JSON's `cli_subcommand_check`); (b) pure-function aggregate: import `run_repeats.aggregate` and call it on each of the 4 committed fixtures' 5 round docs (`phase4-results/{mac2,a37}/results/{short,long}/postfix-parity-{mac,a37}.json` + their `postfix-timing-*-r01..r05.json`), requiring the 7 checks (accuracy.python/rust status PASS, `wrong_fraction_max == 0.0`, `known_divergences == []`, python/rust `decode_errors_total == 0`, regenerated accuracy block == committed). |

**Minimal step:** re-run the pure-function aggregate over the 4 fixtures → write a companion text
file with `# command`, `# tool: python <ver>`, `# host`, `# utc`, `# exit`, `# snapshot_id`,
`# manifest_sha256`, and `# result: PASS (4 fixtures × 7 checks)` + a one-line pointer to
`c14-phase4-schema-fixture.json`. **Gate:** all 7 checks PASS on all 4 fixtures, and the JSON's
`overall` stays `PASS`.

---

## 4. Remediation order (least cost → heaviest)

1. **C9, C10, C11, C15** — read-only greps; trivial, deterministic, no build. (4 companions)
2. **C4 ×2** — local pytest legs, no build. (2 companions)
3. **C14** — pure-function aggregate over committed fixtures, no build host. (1 companion text)
4. **C8** — scratch-venv red leg (needs native-absent venv) + green control. (2 companions)
5. **C12** — full cargo loop on pinned 1.85.0; heaviest; frozen-attribution needs a committed,
   snapshot-matching tree. (1 companion)

**Total: 10 companion files** for the 10 nonconforming current files. No original is edited.

---

## 5. What this plan does **not** do (scope limits)

- **Does not execute** any regeneration — it is read-only; the steps are for a separate authorized
  write task (audit §179: "remediation … under a separate authorized task").
- **Does not patch** any existing header in place (frozen-evidence rule).
- **Does not remediate** historical/superseded files (c1/c2/c3 old, c12 pre-fix) — their missing
  snapshot is expected and they must not be promoted.
- **Does not remediate** the stale `c12-raw-*` logs (not acceptance evidence).
- **Does not cover** C13 (missing CI capture — a different kind of gap) or C16 (Markdown manual
  review, PENDING) — both explicitly out of the six-field run-record scope.

*Read-only plan; only this file written. No evidence, source, plan, config, or Git mutation; no
tests, builds, or benchmarks run.*