# P5 C12 EVIDENCE SHA256 (s26, read-only) — revised per check report

**Date:** 2026-12-17T14:51:53Z (UTC) · **Branch:** `phase5-parity` @ HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`)
**Mode:** READ-ONLY. No source/evidence/plan edit, no git mutation, no benchmark, no re-execution of
the recorded run.
**Task:** record the sha256 of `phase5-results/c12-rust-verification-loop.txt`. This revision applies
the four corrections in `plans/work-p5-c12-evidence-sha-check-s26.md`: **D1** criterion-12 citation
(12–13 → line 16), **D2** criterion-12 scope (five cargo steps only; maturin and native-parity pytest
are extra evidence steps), **D3** the unsupported "generated 04:36Z" for the prior canonical file,
**D4** the wheel name has no live file. All values were re-measured live for this revision; the
original report's evidence identity and content summary stand.

---

## 1. Criterion 12 (corrected citation and scope)

From `plans/phase5-exit-criteria.md:**16**` (not lines 12–13):

> `12. **Rust verification loop passes.** Proof: (cd memdio-rs && cargo fmt --check && cargo clippy
> --all-targets -- -D warnings && cargo test --locked && cargo machete && cargo deny check) exits 0.
> **Local-only.**`

- Lines 12 and 13 of that file are criterion **8** (native-required gate) and criterion **9** (no
  numeric tolerance), not criterion 12 (D1).
- Criterion 12's proof command has **five** steps: `cargo fmt --check`, `cargo clippy
  --all-targets -- -D warnings`, `cargo test --locked`, `cargo machete`, `cargo deny check`.
- The evidence file records two **additional** steps beyond the criterion: `maturin develop
  --locked` and `MEMDIO_PARITY_REQUIRE=1 … pytest -q tests/test_native_python_byte_parity.py`
  (`phase5-results/c12-rust-verification-loop.txt:59–60`). They are extra evidence steps of the C12
  evidence run, not part of criterion 12's proof; the native-parity pytest is criterion 3's proof
  command (`plans/phase5-exit-criteria.md:7`) (D2).

The evidence file is `phase5-results/c12-rust-verification-loop.txt`, whose own required-sequence
block matches the criterion (`:55–58` five steps, then `:59–60` the two extra steps).

## 2. Verified facts (re-measured 2026-12-17, read-only)

| Check | Result |
|---|---|
| File | `phase5-results/c12-rust-verification-loop.txt` |
| Size | **6,875 bytes** (`wc -c` / `ls -l` agree) |
| Line count | **107 lines** (`wc -l`) |
| sha256 | `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` |
| mtime | `2026-12-17 07:46:33Z` (mode 644) |
| git log (last commit) | `dfdef82` 2026-12-17T08:28:07Z `wip(s24): preserve session 24 work, final snapshot evidence and phase6 prep plans` |
| git status | clean (`git status --porcelain -- <path>` = 0 lines; `git ls-files --error-unmatch` succeeds → tracked) |

## 3. Content summary

Header: `CRITERION-12 RUST VERIFICATION LOOP — REFRESHED 2026-12-17 (session 24, toolchain fix)` —
repo `/home/node/work/memdio`, branch `phase5-parity`, HEAD `64fae9be3e4e729893fcbe87dc66d3e42e71062e`
(dirty worktree noted), working directory `memdio-rs/` (`:1–4`).

- Toolchain contract: pinned 1.85.0 (`memdio-rs/rust-toolchain.toml`), MSRV exception approved
  (decision A for vote `v1797491336`), pyo3 0.29.3 fixes RUSTSEC-2026-0176/0177; serde_json/serde
  upgrades for RUSTSEC-2026-0649/0650/0659; yanked 1.0.229 → 1.0.230; `Cargo.lock` sha256
  `d424815f1702c7a39707ec524725b712bf8404f88d8bed0fc2f687bbc06cea95` (hash at `:23` and `:27`).
- Commands and exits: fmt (0), clippy (0), test (0), machete (0), deny (0), maturin (0), pytest
  native parity (0) — all 2026-12-17T07:46:04Z → 07:46:11Z (`:63–69`).
- Test counts: 29 + 72 + 5 + 8 + 1 + 0 + 0 tests, all ok (`:74–81`).
- Native binding rebuilt: `memdio_rs_native.cpython-311-x86_64-linux-gnu.so` (9,188,200 B, sha256
  `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5`, build ID
  `142fc95a3dfc257c9e60c4d83a6d8b58426d1da6`); live at
  `.venv/lib/python3.11/site-packages/memdio_rs_native/…so` with the same size, sha256 and
  `readelf -n` build ID.
- Wheel name `memdio_rs-0.1.0-cp311-cp311-linux_x86_64.whl` is recorded at `:90` ("built by maturin
  1.16.0") but **has no live file**: `find . -name '*.whl'` returns **0**, and
  `memdio-rs/target/wheels` does not exist. It is a provenance record from the maturin step, not a
  verifiable artifact (D4).
- Python/native parity: `11 passed in 1.38s`, exit 0 (`:92–97`).
- Source note: `byte_parity.rs` `flat_slots()` rewritten from unstable `slice::as_chunks` to
  `chunks_exact(4)` (stable at 1.85.0), semantics unchanged.
- Verdict: `C12-VERDICT=PASS` (`:107`); evidence generated `2026-12-17T07:46:29Z` (`:104`); scope
  local Debian 12 x86_64 (`:105–106`), not CI (criterion 13).
- Prior canonical file preserved: `c12-rust-verification-loop-pre-toolchain-fix-s24.txt`
  (23,812 B, stable=1.100.1 toolchain), referenced at `:101–102`.

## 4. Prior canonical file: size and toolchain verified, generation time corrected (D3)

| Element | Live |
|---|---|
| Path | `phase5-results/c12-rust-verification-loop-pre-toolchain-fix-s24.txt` |
| Size / lines | **23,812 B / 531 lines** |
| sha256 | `d32760b87a10cf85f102f771899393cc908d37388e3a32c76106ea2f820946e0` |
| Toolchain | `:7` "Toolchain: stable"; `:36–37` `rustc 1.100.1` / `cargo 1.100.1` |
| Recorded run window | per-step `:10–15`: **04:35:18Z → 04:35:43Z** (chained five-command row ends 04:35:43Z) |
| Raw-log window | `phase5-results/c12-raw-final-s24/start_utc.txt` = 04:35:18Z; `end_utc.txt` = 04:35:31Z; `results.tsv` final `chain_all_five` row 04:35:39Z–04:35:43Z |
| File mtime | `2026-12-17 07:44:35Z` (copy/commit time, not the run time) |

The "generated 2026-12-17T04:36Z" wording appears only as the **current** evidence file's own summary
line about the prior file (`c12-rust-verification-loop.txt:101–102`: "23,812 B, generated
2026-12-17T04:36Z on the stable=1.100.1 toolchain"). The prior file itself contains no "generated"
timestamp, and no raw log records 04:36Z; its last recorded event is 04:35:43Z. Corrected statement:
the prior canonical file was **generated after 04:35:43Z** (the end of its recorded chained run) on
the stable 1.100.1 toolchain; the 04:36Z figure is the evidence file's summary attribution, not a
timestamp present in the preserved file.

## 5. Bottom line

`phase5-results/c12-rust-verification-loop.txt` is **6,875 bytes / 107 lines**, sha256
`743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`, tracked and clean at `dfdef82`.
Criterion 12 evidence (PASS), captured at the s24 freeze HEAD `64fae9b`. Criterion 12 is
`plans/phase5-exit-criteria.md:16` and covers the five cargo steps only; `maturin develop` and the
native-parity pytest are extra evidence steps (the latter is criterion 3's proof); the prior
canonical file's generation time is "after 04:35:43Z", not a recorded 04:36Z; and the wheel name has
no live file.

## 6. Read-only statement

Only this report was written. No source, evidence, plan, decision or review file was edited; no
Git-mutating command; no benchmark, build or test. Facts came from `ls`, `wc`, `sha256sum`, `stat`,
`nl`, `grep`, `git ls-files`, `git status`, `git log`, `find`, `readelf -n`, `cat` of the recorded
raw-log timestamp files, and `.venv/bin/python -V`.

---

*Read-only at HEAD `e1b9066` on 2026-12-17T14:51:53Z; values are capture-time facts.*