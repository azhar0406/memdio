# P5 C12 — run citations audit (session 24)

**Date:** 2026-12-17 UTC · **Capture:** `08:41–08:45Z` · **HEAD:**
`b413cdf88b9412a5afdcad59d0c543b6a8515db1` (branch `phase5-parity`; HEAD advanced from `64fae9b`
during the session while the audited evidence files stayed unchanged — `git status --porcelain` is
empty for every audited path)
**Mode:** READ-ONLY. The only repository write is this file. No evidence, source, plan, or Git file
was edited; no build, test, benchmark, or Git-mutating command was run. Version probes were
`--version` only.

**Inputs**

| Input | Size | Role |
|---|---:|---|
| `phase5-results/c12-raw-final-s24-fix2/` | 13 files | raw logs cited by the canonical loop |
| `phase5-results/c12-raw-final-s24-toolchain-fix/` | 19 files | separate post-doc-edit confirmation run |
| `phase5-results/c12-rust-verification-loop.txt` | 107 lines / 6,875 B | canonical loop evidence |
| `phase5-results/c12-rust-verification-loop-pre-toolchain-fix-s24.txt` | 23,812 B | preserved previous canonical |
| `phase5-results/c12-raw-final-s24/`, `…-fix/` | 11 / 12 files | earlier runs (04:35Z, 07:43Z) |
| `phase5-results/*/versions.txt` (4) + top-level `c12-raw-versions.txt` | 195–835 B | toolchain records |
| `plans/work-p5-c12-toolchain-fix-s24.md` | 184 lines | work record making the run claims |
| `plans/work-p5-c12-evidence-header-check-fix-s24.md` | 186 lines | the document the review critiques |
| `plans/review-p5-c12-evidence-header-check-fix-s24.md` | — | reference review (CHANGES_REQUESTED) |
| `plans/phase5-ci-evidence-plan.md` | §3 `:73–75` | S3 header contract |

---

## 1. Exact directory contents

### 1.1 `phase5-results/c12-raw-final-s24-fix2/` — the loop's actual raw directory

| File | Bytes | sha256 (first 16) | mtime (UTC) |
|---|---:|---|---|
| `clippy.log` | 137 | `278182eeee038983` | 07:46:07 |
| `deny.log` | 638 | `53558af9d3e6a551` | 07:46:09 |
| `end_utc.txt` | 21 | `9e97e43641c6b1bd` | 07:46:11 |
| `fmt.log` | 0 | `e3b0c44298fc1c14` | 07:46:04 |
| `input-hashes.txt` | 1,090 | `edfb510f3e986efa` | 07:45:59 |
| `machete.log` | 139 | `17df39991aecc87a` | 07:46:08 |
| `maturin-develop.log` | 459 | `60e77b7d87c82695` | 07:46:10 |
| `native-provenance.txt` | 377 | `0f719d6a8e26ee63` | 07:46:10 |
| `pytest-native-parity.log` | 793 | `444934e358e28d65` | 07:46:11 |
| `results.tsv` | 352 | `283d66a7fe05a339` | 07:46:11 |
| `start_utc.txt` | 21 | `72994d59985be1e8` | 07:45:57 |
| `test.log` | 6,549 | `4403629f26da4b71` | 07:46:08 |
| `versions.txt` | 195 | `9bfff425aa3c4b63` | 07:45:59 |

**No `chain.log`.** 13 files; `fmt.log` is empty (fmt produced no output).

### 1.2 `phase5-results/c12-raw-final-s24-toolchain-fix/` — 07:47 confirmation run

| File | Bytes | sha256 (first 16) | mtime (UTC) |
|---|---:|---|---|
| `build_end_utc.txt` | 21 | `93f747b75f007e7f` | 07:47:33 |
| `build_start_utc.txt` | 21 | `6a3b280b6a478ff3` | 07:47:33 |
| `cargo-clean-pkg.log` | 39 | `e58cc953e80f9f0e` | 07:47:29 |
| `clippy.log` | 72 | `a41051563a4cb5fc` | 07:47:44 |
| `deny.log` | 638 | `53558af9d3e6a551` | 07:47:46 |
| `end_utc.txt` | 21 | `91a2cdc9774144d3` | 07:47:48 |
| `fmt.log` | 0 | `e3b0c44298fc1c14` | 07:47:44 |
| `input-hashes-post.txt` | 1,358 | `aa6f4e78998662ba` | 07:47:56 |
| `input-hashes-pre.txt` | 1,358 | `aa6f4e78998662ba` | 07:47:22 |
| `lock-versions.txt` | 208 | `de0081d2ec9376a0` | 07:47:56 |
| `machete.log` | 139 | `17df39991aecc87a` | 07:47:45 |
| `maturin-build.log` | 559 | `22e994b37ba3866a` | 07:47:33 |
| `maturin-build.rc` | 2 | `9a271f2a916b0b6e` | 07:47:33 |
| `native-provenance.txt` | 1,566 | `b7b0e4c291272fed` | 07:47:39 |
| `pytest_native.log` | 793 | `32d4d91ec47ea46b` | 07:47:48 |
| `results.tsv` | 512 | `206b7008c981bc1c` | 07:47:48 |
| `start_utc.txt` | 21 | `4640a37e0c20808c` | 07:47:22 |
| `test.log` | 6,670 | `5a4c10cd6b25a246` | 07:47:45 |
| `versions.txt` | 678 | `cb763281f708b44d` | 07:47:22 |

**No `chain.log`.** `deny.log` is byte-identical to fix2's (`53558af9…`); `machete.log` too
(`17df3999…`). `maturin-build.rc` contains `0`.

### 1.3 Context directories

| Directory | Files | `chain.log`? | `chain_meta.txt`? | `results.tsv` |
|---|---|---:|---:|---|
| `c12-raw-final-s24/` (04:35Z) | 11 | **yes** (10,217 B) | **yes** (`chain exit=0 start=04:35:39Z end=04:35:43Z`) | 6 rows incl. `chain_all_five` |
| `c12-raw-final-s24-fix/` (07:43Z) | 12 | no | no | 6 rows, no chain |
| `c12-raw-final-s24-fix2/` (07:46Z) | 13 | no | no | 7 rows, no chain |
| `c12-raw-final-s24-toolchain-fix/` (07:47Z) | 19 | no | no | 6 rows, no chain |

---

## 2. Canonical loop facts (`phase5-results/c12-rust-verification-loop.txt`)

| Fact | Value |
|---|---|
| Lines / bytes | 107 / **6,875 B** |
| sha256 | `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` |
| Command block | `:53–60` |
| Results block (UTC window, exit code) | `:62–69` |
| Raw-log citation | `:99–100` → **`phase5-results/c12-raw-final-s24-fix2/`** |
| Previous canonical | `:101–102` → `c12-rust-verification-loop-pre-toolchain-fix-s24.txt`, 23,812 B, generated 04:36Z on `stable`=1.100.1 |
| Verdict | `:107` `C12-VERDICT=PASS` |

**Commands as written (`:53–60`):**

```text
# COMMANDS (sequential, from memdio-rs/, all with the pinned 1.85.0 toolchain):
#   1) cargo fmt --check
#   2) cargo clippy --all-targets -- -D warnings
#   3) cargo test --locked
#   4) cargo machete
#   5) cargo deny check
#   then: ../.venv/bin/maturin develop --locked
#   then: MEMDIO_PARITY_REQUIRE=1 ../.venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py
```

**Working-directory defect:** the header says "from memdio-rs/", but the pytest target
`tests/test_native_python_byte_parity.py` resolves to `memdio-rs/tests/…`, which does **not** exist
(`ls memdio-rs/tests/test_native_python_byte_parity.py` → No such file); the file is at repository
root `tests/test_native_python_byte_parity.py`. The same line would need `../tests/…` from
`memdio-rs/`, or `tests/…` only from the repository root.

**Results (`:62–69`):** `fmt 07:46:04–05`, `clippy 07:46:05–07`, `test 07:46:07–08`,
`machete 07:46:08`, `deny 07:46:08–09`, `maturin 07:46:09–10`, `pytest 07:46:10–11` — every step
`exit 0`.

---

## 3. The four runs, side by side

### 3.1 `c12-raw-final-s24-fix2/results.tsv` (loop's cited run, 07:45:57–07:46:11Z)

```text
fmt      07:46:04Z .. 07:46:05Z  exit 0
clippy   07:46:05Z .. 07:46:07Z  exit 0
test     07:46:07Z .. 07:46:08Z  exit 0
machete  07:46:08Z .. 07:46:08Z  exit 0
deny     07:46:08Z .. 07:46:09Z  exit 0
maturin  07:46:09Z .. 07:46:10Z  exit 0
pytest   07:46:10Z .. 07:46:11Z  exit 0
```

Seven rows; **no command column** (step names only). These timestamps and exits are exactly the loop
` :63–69` values. `test.log` records `29 + 72 + 5 + 8 + 1 = 115` passed, 0 failed.
`versions.txt` = rustc/cargo 1.85.0, rustfmt 1.8.0-stable, clippy 0.1.85, machete 0.10.1,
cargo-deny 0.22.3, maturin 1.16.0.

### 3.2 `c12-raw-final-s24-toolchain-fix/results.tsv` (07:47:22–07:47:48Z)

```text
fmt            07:47:44Z .. 07:47:44Z  exit 0  cargo fmt --check
clippy         07:47:44Z .. 07:47:44Z  exit 0  cargo clippy --all-targets -- -D warnings
test           07:47:44Z .. 07:47:45Z  exit 0  cargo test --locked
machete        07:47:45Z .. 07:47:45Z  exit 0  cargo machete
deny           07:47:45Z .. 07:47:46Z  exit 0  cargo deny check
pytest_native  07:47:46Z .. 07:47:48Z  exit 0  MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py
```

Six rows; this is the only `results.tsv` in the four runs with a **command column**. `versions.txt`
records `pwd=/home/node/work/memdio`, `head=64fae9be…`, `utc_start=2026-12-17T07:47:22Z`, the
1.85.0 toolchain, and `toolchain=1.85.0-x86_64-unknown-linux-gnu (overridden by
'/home/node/work/memdio/memdio-rs/rust-toolchain.toml')`. The pytest invocation here is
**root-relative** (`.venv/…`, `tests/…`, pwd = repo root), unlike the loop's header text.
`maturin-build.rc` = `0`; `input-hashes-pre.txt` and `input-hashes-post.txt` are byte-identical
(`aa6f4e78…`) and include `rust-ai-tooling.md 960900d7…` and `decisions.md e0b8fdf7…`.
`lock-versions.txt` = pyo3 stack 0.29.3, serde* 1.0.230, serde_json 1.0.157.

### 3.3 `c12-raw-final-s24/results.tsv` (04:35:18–04:35:43Z)

```text
fmt            04:35:18Z .. 04:35:19Z  exit 0
clippy         04:35:19Z .. 04:35:21Z  exit 0
test           04:35:21Z .. 04:35:31Z  exit 0
machete        04:35:31Z .. 04:35:31Z  exit 0
deny           04:35:35Z .. 04:35:36Z  exit 0
chain_all_five 04:35:39Z .. 04:35:43Z  exit 0
```

This is the **only** independently recorded *chained* exit (`chain_meta.txt`: `chain exit=0
start=2026-12-17T04:35:39Z end=2026-12-17T04:35:43Z`; `chain.log` 10,217 B) — and it ran on the
pre-fix `stable`=1.100.1 toolchain, not on 1.85.0. `versions.txt` (452 B) records rustc/cargo
1.100.1, rustfmt 1.11.0, clippy 0.1.100 and has no UTC field.

### 3.4 `c12-raw-final-s24-fix/results.tsv` (07:43:32–07:44:26Z)

Six rows (`fmt`, `clippy`, `test`, `machete`, `deny`, `pytest`), all `exit 0`, 1.85.0. Intermediate
run kept after the `rust-version` addition; no `maturin` row and no chain row.

### 3.5 Toolchain records across captures

| Capture | rustc | cargo | rustfmt | clippy | UTC field | exit field |
|---|---|---|---|---|---|---|
| `c12-raw-final-s24/versions.txt` (04:35Z) | 1.100.1 | 1.100.1 | 1.11.0 | 0.1.100 | **none** | none |
| `c12-raw-final-s24-fix/versions.txt` (07:43Z) | 1.85.0 | 1.85.0 | 1.8.0 | 0.1.85 | none | none |
| `c12-raw-final-s24-fix2/versions.txt` (07:46Z) | 1.85.0 | 1.85.0 | 1.8.0 | 0.1.85 | none | none |
| `c12-raw-final-s24-toolchain-fix/versions.txt` (07:47Z) | 1.85.0 | 1.85.0 | 1.8.0 | 0.1.85 | `utc_start=07:47:22Z` | none |
| top-level `c12-raw-versions.txt` (2026-12-16, older) | 1.79.0 | 1.79.0 | 1.7.0 | **not installed** (exit 1) | none | per-probe |

Live probes at capture: from `memdio-rs/` → rustc/cargo 1.85.0, rustfmt 1.8.0-stable,
clippy 0.1.85 (pin resolves); from repo root → rustc/cargo 1.100.1 (floating stable). This matches
the 07:47 capture and the fix doc's §4 table.

### 3.6 `cargo deny check` warnings

Both `fix2/deny.log` and `toolchain-fix/deny.log` (identical sha) contain exactly three
`warning[license-not-encountered]` blocks — `deny.toml:12 "0BSD"`, `:17 "Unlicense"`, `:18 "Zlib"` —
followed by `advisories ok, bans ok, licenses ok, sources ok`. Exit 0, three non-fatal warnings, as
disclosed.

---

## 4. Exit-code summary

| Evidence | Recorded exits | Chain exit? |
|---|---|---|
| loop `:62–69` | 0 × 7 (fmt, clippy, test, machete, deny, maturin, pytest) | **no** |
| fix2 `results.tsv` | 0 × 7 (same seven) | **no** |
| toolchain-fix `results.tsv` | 0 × 6 (five checks + pytest_native) | **no** |
| `c12-raw-final-s24/results.tsv` + `chain_meta.txt` | 0 × 5 + `chain_all_five` 0 (1.100.1) | **yes (04:35Z only)** |
| intermediate `c12-raw-final-s24-fix/results.tsv` | 0 × 6 | no |

**Consequence:** on the pinned 1.85.0 toolchain there is **no single recorded chained invocation**
whose exit is 0; the only `chain_all_five`/`chain.log` record belongs to the superseded 1.100.1 run.
The criterion-12 pass on 1.85.0 rests on seven (or six) individual zero exits, not on a chained run.

---

## 5. Review assertions vs actual evidence

Reference: `plans/review-p5-c12-evidence-header-check-fix-s24.md`.

| # | Review assertion | Actual evidence | Verdict |
|---:|---|---|---|
| R1 | The 07:46 loop cites `c12-raw-final-s24-fix2/` at `:99–100` | `:99` `RAW LOGS (non-clobber): phase5-results/c12-raw-final-s24-fix2/{…}`; `:100` lists `results.tsv, versions.txt, input-hashes.txt, native-provenance.txt, start/end UTC` — all present | **CONFIRMED** |
| R2 | fix2's seven-row `results.tsv` matches that loop | 7 rows, timestamps `07:46:04–11`, exits 0 × 7, identical to loop `:63–69` | **CONFIRMED** |
| R3 | `c12-raw-final-s24-toolchain-fix/` is a separate subsequent capture, not the loop's raw dir | start 07:47:22, rows 07:47:44–48; loop rows 07:46:04–11; different invocation and input-hash set | **CONFIRMED** |
| R4 | "The latter directory has no `chain.log` despite the claim that both directories do" | toolchain-fix: no `chain.log` — true. But fix2 (the loop's actual raw dir) **also** has none; `chain.log` exists only in `c12-raw-final-s24/` (04:35Z, 1.100.1) | **CONFIRMED but incomplete** |
| R5 | S3 (`phase5-ci-evidence-plan.md:73–75`) requires every evidence file to *begin with* command, tool version, host OS, UTC | S3 text: "Every evidence file must begin with: the exact command line, the tool version …, the host OS, and the UTC timestamp" (`:73–75`) | **CONFIRMED** |
| R6 | 07:46 loop says "from memdio-rs/" but gives `… pytest -q tests/test_native_python_byte_parity.py`; that path is at repo root | loop `:53` header, `:60` command; `memdio-rs/tests/test_native_python_byte_parity.py` absent; root `tests/test_native_python_byte_parity.py` present | **CONFIRMED** |
| R7 | The 07:47 results record a different root-relative invocation | toolchain-fix row: `.venv/bin/python -m pytest -q tests/…`; `versions.txt` `pwd=/home/node/work/memdio` | **CONFIRMED** |
| R8 | Both requested `versions.txt` files and their distinct toolchains match the report and live probes | toolchain-fix 1.85.0 vs `c12-raw-final-s24` 1.100.1; live probes: memdio-rs 1.85.0, root 1.100.1 | **CONFIRMED** |
| R9 | Stated 04:35, 07:46 and 07:47 recorded exits are zero | 04:35: 0×5 + chain 0; 07:46: 0×7; 07:47: 0×6 | **CONFIRMED** |
| R10 | 07:46 raw results match the loop | see R1/R2 | **CONFIRMED** |
| R11 | Self-reference removed | fix doc ends "Prepared for P5-C12-EVIDENCE-HEADER-CHECK-FIX (s24)…", no pointer to itself as another file | **CONFIRMED** |
| R12 | Three `cargo deny` license warnings disclosed | `deny.log` ×2 (identical) each show 0BSD/Unlicense/Zlib warnings; fix doc §3 `:86–88` states them | **CONFIRMED** |

---

## 6. Mismatches with the review / defects that remain in the audited documents

These are where the fixed document (`work-p5-c12-evidence-header-check-fix-s24.md`) still diverges
from the review's findings or from the evidence:

| # | Document claim | Evidence / review | Mismatch |
|---:|---|---|---|
| M1 | Fix doc §1 table calls `c12-raw-final-s24-toolchain-fix/` the "canonical raw versions/results" (`:24–25`, `:97`, `:118`, `:133`) and **never mentions `c12-raw-final-s24-fix2/`** (grep: 0 hits) | The loop's canonical raw dir is **fix2** (`loop:99–100`); toolchain-fix is the later 07:47 confirmation | **RC1 not satisfied**: the actual loop raw dir is omitted; the later run is mislabelled canonical |
| M2 | Fix doc §1 `:31`: "Both raw directories contain `chain.log`, `results.tsv`, `versions.txt` (and the fix dir also `native-provenance.txt`, `maturin-build.log`…)" | c12-raw-final-s24 has chain.log; toolchain-fix does **not**; fix2 does **not**; only the 04:35 dir has `chain.log` + `chain_meta.txt` | **False claim**; review names only the latter, but the omission spans both |
| M3 | Fix doc §2 `:55–60` and §5 `:139–142`: the evidence "**collectively** satisfies the S3 header contract" | S3 `:73–75` requires **every evidence file** to begin with command/tool/host/UTC; raw logs begin with compiler output or pytest warnings (`fix2/clippy.log`, `toolchain-fix/pytest_native.log`) | **RC2 not satisfied**: collective availability is not per-file conformance |
| M4 | Fix doc §3 `:85–86`: "the criterion-12 gate (exit 0 for the five-step chain) is satisfied" | On 1.85.0 there is no chained-exit record; only individual zero exits. The sole `chain_all_five` 0 is the 04:35Z 1.100.1 run | **RC1 not satisfied**: individual exits vs an independent chain exit are not distinguished |
| M5 | Fix doc §2 `:43–45`: "Commands live in `results.tsv` (e.g. `cargo fmt --check`, … plus `pytest_native` in the fix dir)" | Only toolchain-fix's `results.tsv` has a command column; fix2's and `c12-raw-final-s24`'s have step names only | **Overgeneralized**: commands do not live in the loop's cited `results.tsv` |
| M6 | Fix doc does not mention the loop's `memdio-rs/` + `tests/…` path defect | Review R6 and actual file layout confirm the defect | **Omission**: the document under review does not record it |
| M7 | Work doc `work-p5-c12-toolchain-fix-s24.md` §3 says "Run sequentially from `memdio-rs/`" and §4 uses `../tests/…`, but it defers to the canonical loop whose `:60` uses `tests/…` from `memdio-rs/` | The work doc's own path is correct; the loop's is not; the two documents disagree | **Cross-document mismatch** (loop text is the defective one) |
| M8 | Fix doc §1 `:24` calls toolchain-fix `versions.txt` "canonical raw versions"; §4 `:118` justifies it as canonical | Its 07:47 timestamps and `utc_start` are *after* the loop's 07:46 run and after the loop was generated (07:46:29), so it cannot be the source of the loop's rows | **Chronology mismatch**: a later confirmation run cannot be the canonical loop's raw record |

**Confirmed-correct claims (no mismatch):** loop line refs (`:40–45` versions, `:62–69` exits,
`:101–102` previous canonical, 107 lines); canonical sha256 `743c2444…` / 6,875 B; previous loop
23,812 B; the 04:35 `versions.txt` lacks UTC and is 1.100.1; the 07:47 `input-hashes-pre/post` are
identical and include `rust-ai-tooling.md`/`decisions.md`; 115 tests; three deny warnings; the
self-reference is gone.

---

## 7. What a corrected citation set must state

1. **Loop raw dir = `c12-raw-final-s24-fix2/`** (07:45:57–07:46:11Z, 7 rows, 0×7). Cite it by name.
2. **`c12-raw-final-s24-toolchain-fix/` = separate 07:47:22–07:47:48Z confirmation run**, 6 rows,
   root-relative pytest invocation; not the loop's raw dir.
3. **No chained exit on 1.85.0.** The only `chain_all_five` 0 (with `chain.log`/`chain_meta.txt`) is
   the 04:35Z 1.100.1 run; do not present it as the 1.85.0 gate.
4. **S3 is per-file**, not collective: none of the raw logs begins with command/tool/host/UTC; only
   the loop header and `versions.txt` carry those fields.
5. **Loop `:60` path defect:** `tests/…` cannot be resolved from `memdio-rs/`; use `../tests/…` or
   state the repo-root cwd. The 07:47 run used the repo-root form.

---

## 8. Gaps and limits

1. **No re-execution.** All exits are those recorded; no criterion-12 command was rerun (read-only).
2. **Version probes only.** `rustc/cargo/rustfmt/clippy --version` were run read-only from
   `memdio-rs/` and the repo root; no build, maturin, or pytest was run.
3. **mtime ≠ recorded UTC.** File mtimes are filesystem times; the authoritative timestamps are the
   `start_utc.txt`/`results.tsv`/loop fields quoted above.
4. **sha prefixes.** Only 16-hex prefixes are shown for individual files; the canonical loop and
   previous loop hashes are full.
5. **One HEAD moved.** HEAD advanced from `64fae9b` to `b413cdf` during the session, but the audited
   evidence files are unchanged and `git status` is clean for them.

---

## 9. What this task did not do

It did not edit the loop, either raw directory, any `versions.txt`, `work-p5-c12-*`, the review, or
any other file; did not rerun the five checks, pytest, maturin, or a benchmark; and did not run a
Git-mutating command. The only repository write is this audit file.