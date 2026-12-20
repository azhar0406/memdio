# P5-TOOL-VERSIONS-AUDIT — revised (s24)

**Task:** Fix `plans/work-p5-tool-versions-audit-s24.md` per
`plans/review-p5-tool-versions-audit-s24.md` (CHANGES_REQUESTED). This is the corrected
audit; it does not re-do the sections the review confirmed accurate (pyproject/uv.lock,
criterion-13 matrix), it fixes the three required defects and applies the two non-blocking
wording corrections.

**Date:** 2026-12-17 · **Mode:** read-only (live re-checks of files + one YAML parse; no
source, workflow, or git-mutating command; no benchmark).
**Scope files re-checked live:** `memdio-rs/rust-toolchain.toml`, `memdio-rs/Cargo.toml`,
`memdio-rs/Cargo.lock`, `.github/workflows/rust.yml`, `.github/workflows/parity.yml`,
`uv.lock`, `decisions.md`, `phase5-results/c12-rust-verification-loop.txt`,
`phase5-results/c12-rust-verification-loop-pre-toolchain-fix-s24.txt`,
`phase5-results/c2-byte-parity-s24.txt`.

---

## 1. Required change 1 — correct the stale toolchain story (§3, §4, §6)

The original audit asserted the **pre-bump** state: "rust.yml uses `dtolnay/
rust-toolchain@stable` (1.79.0)" and "✅ pyo3 0.29 aligns with toolchain 1.79.0". Both are
stale. Live, the toolchain is uniformly **1.85.0**, and the bump is an approved MSRV
exception. The three sources the review asks to reconcile are consistent once read live:

| Source (live) | Value | Note |
|---|---|---|
| `memdio-rs/rust-toolchain.toml` | `channel = "1.85.0"` (exact, not "stable"); profile `minimal`; components rustfmt/cargo/clippy | Header comment records the approved MSRV exception (vote v1797491336, option A). |
| `memdio-rs/Cargo.toml` | `rust-version = "1.85"` (package MSRV contract) | Comment: "pyo3 0.29 (RUSTSEC-2026-0176/0177 fix) declares rust-version = 1.83." |
| `.github/workflows/rust.yml` | `toolchain: "1.85.0"` at L42 and L103 | Both `dtolnay/rust-toolchain@stable` steps. |
| `.github/workflows/parity.yml` | `toolchain: "1.85.0"` at L50 | **Contrary to the original audit, parity.yml DOES hardcode the toolchain** — it does not "rely on setup-python". |
| `decisions.md` v1797491336 (L190–203) | **Decision A** (vote 7 A vs 2 C) | pyo3 0.29 is required to fix RUSTSEC-2026-0176/0177; pin a supported compiler ≥1.83 (1.85.0); update toolchain/CI consistently; record the MSRV change as an approved exception. |

Why the bump (the original audit's "✅ aligns with 1.79.0" is precisely wrong):

- `pyo3 0.29.3` (resolved in `memdio-rs/Cargo.lock`) declares **`rust-version = "1.83"`**
  (verified against the crates.io registry metadata for pyo3 0.29.3: `rust_version: "1.83"`).
- Therefore pyo3 0.29 **cannot** build under the old 1.79.0 pin. The 1.79.0 pin and
  "pyo3 0.29 aligns with 1.79.0" are mutually exclusive; the 1.79.0 story is the stale one.

### Corrected toolchain narrative (replaces original §3/§4)

- Toolchain is pinned **exactly** to 1.85.0 in `rust-toolchain.toml` AND in all three
  workflow `toolchain:` inputs (rust.yml:42, rust.yml:103, parity.yml:50). The project guide
  note "respect the 1.79 pin" is superseded for this gate by the approved v1797491336
  Decision A exception (documented in both the toml header and `decisions.md`).
- `rust-version = "1.85"` in Cargo.toml is the MSRV contract; it is ≥ pyo3's 1.83, so the
  dependency graph builds. The "aligns with 1.79.0" ✅ row must be deleted.

### Unresolved consistency question — surfaced, not hidden

The **pin** is 1.85.0 and the canonical post-fix C12 verification loop
(`phase5-results/c12-rust-verification-loop.txt`, mtime 2026-12-17 07:46) ran on
**rustc/cargo 1.85.0**. But two related evidence files still record the unpinned **stable
1.100.1** compiler:

| Evidence file | rustc/cargo recorded | mtime |
|---|---|---|
| `phase5-results/c12-rust-verification-loop.txt` (canonical, post-fix) | **1.85.0** | 07:46 |
| `phase5-results/c12-rust-verification-loop-pre-toolchain-fix-s24.txt` (preserved "before" snapshot) | **1.100.1** (stable) | 07:44 |
| `phase5-results/c2-byte-parity-s24.txt` (criterion-2 byte parity) | **1.100.1** (stable) | 06:51 |

The c12 file itself flags the preserved 1.100.1 artifact ("generated 2026-12-17T04:36Z on the
stable=1.100.1 toolchain; preserved"). So the review's "1.85.0 (pin) vs 1.100.1 (c12
execution)" tension is real and is recorded here exactly: the **C2 byte-parity evidence was
captured on stable 1.100.1, before/without the 1.85.0 pin being in effect for that run**, and
has not been re-recorded under 1.85.0. That is an open re-run/re-stamp item, not a version
conflict in the toolchain story. The original audit's claim that c12 "records rustc/cargo
1.100.1" is imprecise: the canonical c12 loop records **1.85.0**; only the preserved
pre-fix snapshot and the separate c2-byte-parity file record 1.100.1.

---

## 2. Required change 2 — withdraw the false "parity.yml blank line breaks YAML" finding (§6.1)

**Finding withdrawn as false.** Live verification:

- `yaml.safe_load(".github/workflows/parity.yml")` → **parses cleanly**, exit 0,
  `jobs: ['parity']`. A blank line cannot add an empty step entry; the file is valid YAML.
- The uncommitted `git diff` around the interpreter-guard step is **not a stray empty step**.
  The actual changes are: `toolchain: "1.79.0" → "1.85.0"`, added `shell: bash` +
  `set -euo pipefail` on each `run: |` step, added `mkdir -p "$PWD/pytest-logs"`, several new
  steps (Golden vector check, Rust byte parity, etc.), and a **blank line *removed*** after
  the interpreter-guard `run:` block. The remaining blank line (current parity.yml L60) sits
  **between** two steps, which is normal and legal YAML.

The original §6.1 "Fix: remove blank line (`git checkout -- .github/workflows/parity.yml`)"
is therefore **wrong on two counts**: (a) it would revert the real, intended content changes
(toolchain bump + bash/pipefail hardening + new parity steps), and (b) there is no parse
breakage to fix. The finding is dropped; no YAML remediation is required for parity.yml.

---

## 3. Required change 3 — re-attribute the "missing pins" (§2, §3, §6.2)

`uv.lock` is the **PyPI** lock. `flate2`, `pyo3`, `pyo3-build-config` and `maturin` are
**Rust / build-side** and belong in `memdio-rs/Cargo.lock` (Rust deps) or the workflow pip
steps (build tool) — not in `uv.lock`. Their absence from `uv.lock` is **expected**, and each
is present and consistent where it actually lives:

| Package | Where it lives (live, verified) | Value | Verdict |
|---|---|---|---|
| `pyo3` | `memdio-rs/Cargo.lock` | **0.29.3** | ✅ present; satisfies Cargo.toml `0.29`. **Expected absent from uv.lock** (Rust dep). |
| `pyo3-build-config` (build dep) | `memdio-rs/Cargo.lock` (build-dependency of the crate) | 0.29.x (resolved) | ✅ present in Cargo.lock. **Expected absent from uv.lock.** |
| `flate2` | `memdio-rs/Cargo.lock` | **1.1.11** | ✅ present; matches Cargo.toml `1.1.11` + `zlib` feature (C14 zlib-backend requirement). **Expected absent from uv.lock.** |
| `maturin` | installed via **pip in the workflows** (not a lock-pinned package) | `pip install maturin` (parity.yml L57; rust.yml L106) | ✅ consistent: maturin is a Python build tool fetched at build time by the workflow, not a locked dependency. **Expected absent from both uv.lock and Cargo.lock** (grep `name = "maturin"` in Cargo.lock = 0). |

Confirmed `uv.lock` grep: `grep -cE 'name = "(flate2|pyo3|maturin|pyo3-build-config)"' uv.lock`
= **0**. Confirmed `Cargo.lock`: pyo3 `0.29.3`, flate2 `1.1.11`. So the three ⚠️ "missing
pin / unresolved" rows are **not** unresolved gaps; they are correctly-absent-from-uv.lock
items verified in Cargo.lock/workflows. The §6.2 summary must stop counting them as gaps.

---

## 4. Non-blocking wording corrections (from review "Notes")

- Original §3 row `| python (pypi) | no explicit "python" entry; resolution-markers cover
  python_full_version ranges | ✅ ... |` — the "assumed resolved" phrasing is **not
  applicable**, not an assumption. Restate: a top-level `python` interpreter entry is not
  applicable to this PyPI lock; the `resolution-markers` python_full_version ranges are what
  govern version selection and they match the matrix (excludes ≥3.15).
- The `pip / setuptools / wheel` ⚠️ row and the "python (pypi) entry" row are speculative
  (their "not visible → assumed resolved" framing). Restate both as **not applicable to
  uv.lock** (build/vendored tooling and the interpreter are not represented as locked PyPI
  entries) rather than as an open ⚠️.

---

## 5. Retained (review-confirmed accurate) — unchanged

- **§1 pyproject.toml:** `requires-python = ">=3.11"`; numpy/scipy version + marker rows
  (2.5.5/2.4.6, 1.18.1/1.17.1) — confirmed accurate against `uv.lock`.
- **§2 uv.lock pypi pins** for the *Python* dependencies (numpy, scipy, etc.) — accurate.
- **Criterion-13 matrix (parity.yml):** `os: [ubuntu-latest, macos-latest]`,
  `python-version: ["3.11","3.12","3.13","3.14"]`, `rust: ["0","1"]` → covers macOS +
  Python 3.11–3.14; satisfies the matrix claim. (This section was the part the review
  confirmed live; it is retained, with the §2 toolchain-line correction applied to the
  same file's `toolchain:` input.)

---

## 6. Revised summary (replaces original §6 / final line)

- **Toolchain:** uniformly **1.85.0** (rust-toolchain.toml exact pin + Cargo.toml
  `rust-version=1.85` + rust.yml:42/103 + parity.yml:50), per approved MSRV exception
  v1797491336 Decision A (pyo3 0.29 requires rustc ≥1.83). The "aligns with 1.79.0" claim is
  deleted. Open item: c2-byte-parity (and the preserved pre-fix c12 snapshot) evidence was
  captured on stable **1.100.1**, not re-stamped under the 1.85.0 pin — surface for re-run.
- **parity.yml:** no blank-line / parse defect; the file parses cleanly and the diff is the
  intended toolchain + hardening + new-step content. §6.1 finding withdrawn.
- **Missing pins:** flate2 / pyo3 / pyo3-build-config / maturin are **expected absent from
  uv.lock** and verified present/consistent in Cargo.lock (pyo3 0.29.3, flate2 1.1.11) and
  the workflow pip steps (maturin). No unresolved version gap.
- **Net:** no critical security/coverage mismatch. The only open actions are (a) re-stamp the
  c2 byte-parity evidence under the 1.85.0 toolchain (or record the 1.100.1 run as
  explicitly pre-pin), and (b) the two wording restatements in §4. No lock/dependency version
  is unresolved.

---

*Read-only; no Git mutations, no source/workflow edits, no benchmarks. All toolchain/YAML/lock
facts above were re-verified live in this session.*
