# Phase 3 — Wheel Evidence Inventory (D-3)

Date: 2026-12-12. Read-only audit; nothing was built, installed, or run remotely.
Scope: state what is genuinely proven, and where, for each Phase 3 wheel target, vs. what is merely assumed.
Evidence sources used: `docs/releases/phase0/provenance.md`, `.cao-templates/20261205-phase0-resume/*` (correctly: `.cao-tasks/20261205-phase0-resume/`), `docs/history/`, `plans/phase-plan-r5.md`, `plans/phase3-wheel-matrix.md`, `git log`.

## Legend

- **VERIFIED** — bytes exist locally (or existed archived), SHA-256 recorded and re-checked, plus tag/link/install evidence.
- **BUILT-UNVERIFIED** — a build is recorded (CI or local) but the artifact bytes are not archived/verified, or the wheel exists locally with no verification trail.
- **NOT BUILT** — no artifact and no build record exists anywhere.

## Target 1: `cp311-cp311-manylinux_2_34_x86_64` (Linux x86_64, CPython 3.11)

**Status: VERIFIED (build-tree provenance caveat disclosed, then resolved per §7.2).**

- Filename: `memdio_rs-0.1.0-cp311-cp311-manylinux_2_34_x86_64.whl`
- Size: **329,668 B**; SHA-256: `1becd96cc11da290286448a489f2774e388669696ab932bb74e7f886e67b18d2`
- Contains: `memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so` (755,536 B)
- Where proven:
  - `.cao-tasks/20261205-phase0-resume/postfix-SOURCE_HASHES.txt` L81–83 (hash, size, SO entry)
  - `.cao-tasks/20261205-phase0-resume/e4-execution-result.md` (L11–14, §7.1–7.2), `docs/releases/phase0/provenance.md` (wheels table), `plans/phase3-wheel-matrix.md` (E4 table).
  - Link/readelf evidence: `readelf -d`: **0** DT_NEEDED `libpython` of 4 NEEDED (`libgcc_s.so.1`, `libm.so.6`, `libc.so.6`, `ld-linux-x86-64.so.2`); `readelf --dyn-syms`: **78** undefined Py-family symbols (76 `Py*` + 2 `_Py*`); `readelf --version-info` max symbol version **GLIBC_2.34** (independently supports the `manylinux_2_34` floor).
  - Install evidence: fresh `/tmp/venv` on Agent37 (Debian 12, glibc 2.36, x86_64) from the two wheels with `--no-deps`, repo absent from `sys.path`, `PYTHONPATH` unset; validated on a fresh isolated cp311 host on 2026-12-10 (`e4-execution-result.md` §Agent37 leg). Note: those historical runs created/deleted ephemeral Agent37 instances; **creating Agent37 instances is not authorized going forward without explicit user approval** — future verification must use pre-existing, authorized hosts only.
  - Rebuild reproducibility: §7.1 — independent rebuild SHA256 **matched** §1 exactly (3/3 wheels).
- Caveats (disclosed, not blocking): the original Linux build-tree MD5 capture (`e4-a37-buildtree-md5.md`) was not retained; the §7.2 first-party record supersedes it (14/14 manifest MDs matched immediately before build). The Agent37 instance used for the 2026-12-09 build was deleted before re-capture.
- Local byte copy present at `.cao-tasks/20261205-phase0-resume/postfix-linux-wheel-artifact/` (sha `1becd96c…` re-confirmed in this audit) plus earlier build generations in `codec-target-artifact/`, `linux-rebuild-artifact/`, `linux-wheel-artifact/` (different hashes — superseded builds, do not cite as release bytes).
- No auditwheel run is recorded anywhere — the `manylinux_2_34` tag is supported by readelf version-info evidence, not by auditwheel.

## Target 2: `cp312-cp312-macosx_11_0_arm64` (macOS arm64, CPython 3.12)

**Status: VERIFIED.**

- Filename: `memdio_rs-0.1.0-cp312-cp312-macosx_11_0_arm64.whl`
- Size: **291,390 B**; SHA-256: `1b9f8aba6a356b9d1f405ba7231ad4988200852c7f247d17a7edeecf38543fe3`
- Contains: `memdio_rs_native/memdio_rs_native.cpython-312-darwin.so` (673,432 B)
- Where proven:
  - `.cao-tasks/20261205-phase0-resume/postfix-SOURCE_HASHES.txt` L77–79 (hash, size, SO entry, REBUILT flag).
  - `.cao-tasks/20261205-phase0-resume/e4-execution-result.md` L13 (validation row); Mac leg re-verified 2026-12-10: 14/14 manifest MD5 match on `/tmp/macrebuild`, wheel SHA256 reproduced from `/tmp/macout` identical to archived copy.
  - `docs/releases/phase0/provenance.md` wheels table (hash verified on operator host **and** on the hosts).
  - `plans/phase3-wheel-matrix.md` recorded-E4 table.
- Link evidence: `otool -L`: **no** `Python.framework` / libpython dependency (deps: `@rpath` self + `libiconv.2.dylib` + `libSystem.B.dylib`); `nm -u`: **77** undefined Py symbols (79 in the §7 recheck on the unchanged binary — SHA256 identical, disclosed as counting-method difference, not artifact difference).
- Local byte copy present at `.cao-tasks/20261205-phase0-res
ume/postfix-mac-wheel-artifact/` (hash re-confirmed in this audit); superseded generations in `mac-rebuild-artifact/` (`4e2184a7…`), `target-wheel-artifact/` (`a66e4974…`), `codec-target-artifact/` (`1d7719a5…`).
- Minimum-OS runtime claim (`macosx_11_0`) is filename/tag-derived; no runtime test on macOS 11 itself is recorded. Deployment-target evidence in Mach-O load commands was proposed in the Phase 3 plan but not yet produced.

## Target 3a: `cp312-cp312-manylinux_2_34_x86_64` (Linux x86_64, CPython 3.12)

**Status: NOT BUILT.**

- No wheel bytes, no CI job receipt, no filename record anywhere in the repo (grep of `plans/`, `docs/`, `.cao-tasks/`, workflows finds only "Pending" rows: `plans/phase3-wheel-matrix.md` targets table; `plans/phase-plan-r5.md` L183 explicitly lists "cp312/cp313 Linux wheels" as genuinely unverified).
- Assumed only in the sense that the PyO3/maturin setup (PyO3 0.26, per-minor wheels, no `abi3` feature — `memdio-rs/Cargo.toml` L31) is expected to produce it; that expectation is unproven.

## Target 3b: `cp313-cp313-manylinux_2_34_x86_64` (Linux x86_
64,
 CPython 3.13)

**Status: NOT BUILT** (as a verified release artifact). Nuance: a `cp314-cp314-manylinux` Linux wheel was built by CI run `48561980378` (Ubuntu legs ran Python 3.14), per `.cao-tasks/20261205-phase0-resume/macos-ci-run-result.md` L6–7/L46–49 — but that artifact was **not archived** and no cp313 Linux wheel exists at all. So cp313-Linux = NOT BUILT; the CI 12/12-green claim at `6f7ba48` covers cargo tests across 3.11–3.14 but the wheel matrix is **not** demonstrated (`plans/phase-plan-r5.md` Rust-CI row, R11 B4).

## Companion: `memdio-0.2.0-py3-none-any.whl` (pure Python)

**Status: VERIFIED.**

- Size **61,538 B**; SHA-256 `48e58543ccf3ed0e60dc128ac70e7c2fbad0756069034d1d8f15d8fd1de83df5`; no `.so` entries (`SO_ENTRIES []`).
- Where: `postfix-SOURCE`
_HASHES.txt` L85–86; `provenance.md` wheels table; §7.1 rebuild SHA match; local copy at `.ca`
o-tasks/20261205-phase0-resume/postfix-pure-wheel-artifact/` (hash re-confirmed).
- Claimed compatibility CPython 3.11–3.14 is from `pyproject.toml`; only 3.11 (Agent37) and 3.12 (Mac) runtimes were actually exercised.

## Non-release wheels found in this audit (context, not release evidence)

| File | Size | SHA-256 (prefix) | Status |
|---|---:|---|---|
| `dist/memdio_rs-0.1.0-cp314-cp314-macosx_11_0_arm64.whl` | 289,318 | `f95a6b4cee67eeb3…` | **BUILT-UNVERIFIED** — local build, untracked by git, no provenance record; note `cp314-macOS` was previously asserted not to exist (that claim is true only for CI artifacts; a local cp314 macOS wheel does exist in `dist/`) |
| `dist/memdio_rs-native-0.1.0-cp314-cp314-macosx_11_0_arm64.whl` | 289,318 | `f95a6b4cee67eeb3…` (identical bytes) | same |
| `dist/memdio-0.2.0-py3-none-any.whl` | 55,820 | `5d08acd3537d267e…` | BUILT-UNVERIFIED — **hash differs** from the verified release pure wheel (`48e58543…`, 61,538 B); do not conflate |
| CI artifacts from run `48561980378` (cp313 macOS wheel; cp314 manylinux wheel) | — | — | BUILT-UNVERIFIED — bytes never archived |

## Summary table

| Target | Status | Key evidence location |
|---|---|---|
| cp311 Linux manylinux_2_34 | VERIFIED | postfix-SOURCE_HASHES.txt, e4-execution-result.md §7, provenance.md |
| cp312 macOS arm64 | VERIFIED | same |
| pure py3 (0.2.0) | VERIFIED | same |
| cp312 Linux | NOT BUILT | phase-plan-r5.md L183, phase3-wheel-matrix.md |
| cp313 Linux | NOT BUILT | same (+ macos-ci-run-result.md shows only cp314-Linux CI bytes, unarchived) |
| cp314 macOS (dist/) | BUILT-UNVERIFIED | local `dist/`, untracked |
| cp313 macOS / cp314 Linux (CI) | BUILT-UNVERIFIED | macos-ci-run-result.md (no bytes) |

## Open items for Phase 3 exit

1. Build and archive cp312/cp313 Linux wheels with per-cell receipts (readelf, no-libpython, exact interpreter capture — per `phase3-wheel-matrix.md` steps 1–3).
2. Fix the CI interpreter-selection bug (macOS legs resolved to 3.13, Ubuntu to 3.14) and prove all eight cells at one candidate SHA.
3. Decide auditwheel usage: manylinux_2_34 compliance is currently evidenced by readelf symbol-version data only; an `auditwheel show` run on cp311 would close that gap cheaply (on an authorized pre-existing Linux host only — no instance creation).
4. Either verify or remove the untracked `dist/` artifacts before any Phase 3 release cut; record whether cp314-macOS is in scope.

## Authorization note

No remote access, builds, or instance lifecycle operations were performed for this audit (read-only local inspection of the repo and archives). The Agent37/Mac Mini references above are historical records from Phase 0 E4/E6 documentation only. Per supervisor correction (2026-12-12): Agent37 instance creation is **not authorized; requires explicit user approval**, and Mac Mini SSH is read-only inspection unless a task explicitly authorizes a build.
