# P5 C13 — CI triggers / matrix / artifacts audit (s24)

**CAPTURE:** 2026-12-17 09:56Z · HEAD `6a8e587` · **Mode:** read-only. Only this file written.
No workflow, source, plan, config, or Git file was touched; no network, no CI run.

**Task:** read `.github/workflows/parity.yml` and `rust.yml` and list, for each: triggers (push
branches, PRs), matrix cells, artifact names/retention; state whether a push to `phase5-parity`
triggers the parity workflow; and note any discrepancy vs criterion 13.

**Criterion 13 text** (`plans/phase5-exit-criteria.md:17`):
> **CI parity matrix is green for every claimed target.** Proof: `.github/workflows/parity.yml`
> has Ubuntu and macOS × Python 3.11–3.14 × `MEMDIO_USE_RUST=0,1`, and
> `gh run list --workflow=parity.yml --limit 1` identifies a successful run with all matrix jobs
> successful; no target silently dropped. **CI runners; no benchmark host.**

---

## 1. `parity.yml` — triggers (L3–6)

```yaml
on:
  push:            # no `branches:` filter  → ALL branches
  pull_request:    # no filter              → ALL pull requests
  workflow_dispatch:                     # manual
```

| trigger | scope | fires on push to `phase5-parity`? |
|---|---|---|
| `push:` | **all branches** (no `branches:` restriction) | **YES** |
| `pull_request:` | all PRs (no `branches`/`types` restriction) | only if a PR is opened |
| `workflow_dispatch:` | manual | n/a |

**Answer to the task's question:** **YES — a push to `phase5-parity` triggers the Parity
workflow**, because `push:` carries no `branches:` filter and therefore fires on push to every
branch (including `main` and all feature branches). The workflow is *not* restricted to protected
branches or to PRs.

## 2. `parity.yml` — matrix (L32–37)

```yaml
strategy:
  fail-fast: false
  matrix:
    os: [ubuntu-latest, macos-latest]
    python-version: ["3.11", "3.12", "3.13", "3.14"]
    rust: ["0", "1"]
```

- **16 cells** = 2 OS × 4 Python × 2 `MEMDIO_USE_RUST` (`matrix.rust` → env `MEMDIO_USE_RUST`,
  L108).
- `fail-fast: false` — every cell runs even if another fails.
- Rust toolchain pinned `1.85.0` (L50).
- Job name: `${{ matrix.os }} py${{ matrix.python-version }} rust=${{ matrix.rust }}` (L29).

## 3. `parity.yml` — artifacts / retention (L199–217)

| artifact name | `if:` | path | retention-days |
|---|---|---|---:|
| `parity-failure-${{ matrix.os }}-py${{ matrix.python-version }}-rust${{ matrix.rust }}` | `failure()` | `tests/parity_vectors/`, `pytest-logs/` | **7** |
| `junit-${{ matrix.os }}-py${{ matrix.python-version }}-rust${{ matrix.rust }}` | `always()` | `junit.xml`, `pytest-logs/` | **7** |

- **16 artifacts per run** per naming (one per cell) for each of the two artifact types.
- `parity-failure-*` is **failure-only**; `junit-*` is uploaded on **`always()`** (green *and*
  red runs), so the green-run evidence (`junit.xml` + `pytest-logs/`) is retained 7 days.

---

## 4. `rust.yml` — triggers (L3–5)

```yaml
on:
  push:            # no `branches:` filter  → ALL branches
  pull_request:    # no filter              → ALL pull requests
```
(no `workflow_dispatch:`)

**A push to `phase5-parity` also triggers the Rust workflow** (same unrestricted `push:`).

## 5. `rust.yml` — matrix

| job | matrix | cells | runs-on |
|---|---|---:|---|
| `rust-test` | `python-version: ["3.11","3.12","3.13","3.14"]` | 4 | `ubuntu-latest` |
| `rust-wheel` | `os: [ubuntu-latest, macos-latest]` × `python-version: ["3.11","3.12","3.13","3.14"]` | 8 | `${{ matrix.os }}` |

- **12 cells total** (4 + 8). `fail-fast: false` in both.
- Rust toolchain pinned `1.85.0` (L42, L103).
- `rust-test` steps: `cargo test`, `cargo test --features bench --benches`, `cargo test --locked
  --test byte_parity`.
- `rust-wheel` steps include a `python-guard` (interpreter must match matrix minor), wheel-tag
  assertion, and link-invariant checks (Linux `readelf` / macOS `otool`+`nm`).

## 6. `rust.yml` — artifacts / retention

**None.** `rust.yml` has **no `actions/upload-artifact` step and no `retention-days`** (verified:
the only `if:` lines are the two OS-specific link-invariant conditions at L141/L183). Wheels and
logs are not uploaded as CI artifacts by this workflow.

---

## 7. Discrepancies vs criterion 13

Criterion 13 is **CI-only** and its proof has two parts: (a) the *structure* of `parity.yml`, and
(b) a *successful run* identified by `gh run list`.

| # | point | status |
|:---:|---|---|
| A | **Structure** — Ubuntu + macOS × Python 3.11–3.14 × `MEMDIO_USE_RUST=0,1` | **MET** (structurally). `ubuntu-latest`+`macos-latest` × `["3.11","3.12","3.13","3.14"]` × `["0","1"]` = 16 cells. ✓ |
| B | **`gh run list` successful-run proof** | **NOT VERIFIABLE here.** `gh` is not installed on this host (read-only; no network). The green-run clause requires CI access and cannot be confirmed in this audit. |
| C | **"no target silently dropped"** | **Flagged (not a silent drop, but an exclusion).** L116 `-k "not test_c6_1mib"` explicitly deselects the 1 MiB test from the CI parity pytest run. It is an *explicit* `-k` (so not *silent* under the criterion's exact wording), yet it is a test excluded from every CI matrix cell. This is a known open decision (whether `test_c6_1mib` belongs in the CI matrix). It should be documented as an intentional, visible exclusion, not left implicit. |
| D | **Trigger scope** (context, not a violation) | `push:` has no branch filter → Parity runs on **all** branches, not just `main`/PRs. Relevant to "does a push to `phase5-parity` trigger Parity" (yes) but not itself a criterion-13 defect. |
| E | **Red leg is single-cell** (context, not a violation) | The native-required gate (red leg) runs only on the one cell `ubuntu-latest / py3.11 / rust=0` (L121). By design the red leg is demonstrated once; it does **not** run on all 16 cells. Not a criterion-13 defect, noted for completeness. |
| F | **Retention** (context) | Both `parity.yml` artifacts use `retention-days: 7`. `junit-*` is `always()` (covers green runs), `parity-failure-*` is `failure()`. Consistent with a 7-day retention; the green-run evidence lives in the `always()` `junit-*` artifact. |

**Bottom line:** `parity.yml` **structurally satisfies** the criterion-13 matrix (16 cells,
Ubuntu+macOS × py3.11–3.14 × USE_RUST 0/1). The two things that keep criterion 13 from being
*proven* in this read-only audit are (B) the `gh run list` successful-run check, which needs CI
access, and (C) the explicit `-k "not test_c6_1mib"` exclusion, which must be reconciled with the
"no target silently dropped" clause (it is a visible, explicit exclusion of one test, not a
silently dropped target).

*Read-only; only this file written. No workflow/source/plan/config/Git mutation; no CI run; no
network.*