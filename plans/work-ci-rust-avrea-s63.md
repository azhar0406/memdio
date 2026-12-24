# Task AB — rust.yml: route macOS wheel cells to Avrea (s63)

Date: 2026-12-23. Local-only change on `phase6-archive`; one commit; nothing pushed, no tags.
Companion to Task Z (parity.yml, commits 1e483e8 + f9f2fdd). Allowed files: this file and
`.github/workflows/rust.yml` only.

## What changed (.github/workflows/rust.yml)

1. **Triggers**: added `workflow_dispatch:` to `on:` (push and pull_request unchanged), so the
   macOS cells can be exercised with one manual run without pushing a tag.
2. **Header comment**: documents the abstract-OS matrix and the `runs-on` mapping (same wording
   pattern as parity.yml).
3. **rust-wheel job**:
   - `runs-on: ${{ matrix.os == 'ubuntu-latest' && 'ubicloud-standard-4' || 'avrea-macos-26-8-vcpu' }}`
     — identical mapping-expression pattern to parity.yml. The only concrete runner labels used
     anywhere in the workflow are `ubicloud-standard-4` and `avrea-macos-26-8-vcpu`; no
     `-latest`/`macos-27` labels are ever used as runner labels (abstract matrix values
     `ubuntu-latest`/`macos-latest` are matrix names only).
   - Matrix `os` is now a **dynamic dimension** (same expression as parity.yml):
     `${{ (github.event_name == 'workflow_dispatch' || (github.event_name == 'push' && (github.ref == 'refs/heads/main' ... ))) && fromJSON('["ubuntu-latest", "macos-latest"]') || fromJSON('["ubuntu-latest"]') }}`
     (see file for exact text).
   - `continue-on-error: ${{ matrix.os == 'macos-latest' }}` — keyed to the **abstract** matrix
     value; macOS cells stay non-blocking, Linux cells blocking. `fail-fast: false` unchanged.
4. **OS-gated steps** (the Task Z reviewer bug class, parity.yml line 136): both wheel
   link-invariant steps previously used `if: runner.os == 'Linux'` / `if: runner.os == 'macOS'`.
   They now compare the **abstract matrix values**: `if: matrix.os == 'ubuntu-latest'` and
   `if: matrix.os == 'macos-latest'`. Gating is therefore evaluated at workflow-compile time and
   cannot go stale against a runner label.
5. **rust-test job**: unchanged, Linux-only, `runs-on: ubicloud-standard-4` (pre-existing line).
6. Unchanged invariants: all third-party `uses:` keep their existing 40-char SHA pins
   (checkout `11d5960…` v4, setup-python `a26af69…` v5, rust-toolchain `e3de266…` stable);
   `permissions: contents: read`; no secrets; no `${{ }}` interpolation inside any `run:` block
   (verified by a YAML walk over all three workflows: `interp-in-run: none` for ci.yml,
   parity.yml, rust.yml).

## matrix.os audit (every reference in rust.yml)

| Site | Before | After |
|---|---|---|
| job `name:` | `${{ matrix.os }}` (concrete `ubicloud-standard-4`/`macos-latest`) | `${{ matrix.os }}` (abstract display names; matches parity.yml) |
| `runs-on` | `${{ matrix.os }}` | mapping expression → ubicloud-standard-4 / avrea-macos-26-8-vcpu |
| matrix `os:` | `[ubicloud-standard-4, macos-latest]` | dynamic gated expression |
| `continue-on-error` | (absent) | `matrix.os == 'macos-latest'` (abstract) |
| Linux link-invariant step | `if: runner.os == 'Linux'` | `if: matrix.os == 'ubuntu-latest'` (abstract) |
| macOS link-invariant step | `if: runner.os == 'macOS'` | `if: matrix.os == 'macos-latest'` (abstract) |

No `if:` in rust.yml compares a concrete runner label; no stale-label comparison of the kind the
Task Z reviewer caught (parity.yml line 136, fixed in f9f2fdd).

## Matrix gating logic

macOS cells are included only when: `workflow_dispatch`, OR (`push` AND (`refs/heads/main` OR
`refs/tags/v*`)). Branch pushes and pull_request runs get `["ubuntu-latest"]` only (Linux cells).
Gating was verified by simulating the expression against 6 event/ref combinations (main push ✓,
feature-branch push ✓, v-tag push ✓, non-v tag ✓, pull_request ✓, dispatch from a non-main
branch ✓ — all match intent).

## Cell / cost picture (labelled ESTIMATE)

- Before: rust-wheel ran 8 cells (4 Linux Ubicloud + 4 GitHub-hosted `macos-latest`) on **every**
  push/PR; GitHub-hosted macOS minutes carry a 10× billing multiplier on private repos and were
  the flaky-capacity leg.
- After: every push/PR runs Linux only — rust-test 4 cells + rust-wheel 4 Linux cells (unchanged
  Ubicloud Standard 4 footprint). macOS wheel cells (4: Python 3.11–3.14) run only on main
  pushes, `v*` tags and manual dispatch, on self-hosted `avrea-macos-26-8-vcpu`.
- ESTIMATE: a maturin release build + link-invariant check is roughly 3–6 min per macOS cell →
  ~12–24 Avrea macOS runner-minutes per gated run; branch pushes/PRs drop those 4 cells entirely
  (~50% fewer wheel cells per PR; no GitHub macOS multiplier at all since the runner is
  self-hosted). Self-hosted cost is runner wall-clock, not GitHub Actions minutes.

## Validation performed

- **zizmor 1.33.1** over `.github/workflows/` (ci.yml + parity.yml + rust.yml): **0 findings**
  ("No findings to report. Good job! (7 suppressed)" — suppressions are pre-existing, unrelated
  to this change).
- **actionlint 1.7.7** (downloaded to /home/node/tmp; per-file exit codes): parity.yml exit 0
  (clean). ci.yml exit 1 and rust.yml exit 1, each for exactly one pre-existing `[runner-label]`
  diagnostic on the static `runs-on: ubicloud-standard-4` (ci.yml:12, rust.yml:36 — both
  unchanged by this task). These are the expected custom-label diagnostics; rust.yml's new
  expression-based `runs-on`/matrix are not statically flagged. **No new actionlint diagnostics
  introduced by this change.** (An actionlint.yaml `self_hosted` label config would silence the
  two pre-existing notes but is outside this task's allowed files.)
- YAML parse of all three workflows with PyYAML: valid; dynamic `os` dimension loads as a string
  expression (expected — GitHub evaluates it).

## How to test with one manual workflow_dispatch

1. GitHub → Actions → "Rust" workflow → **Run workflow** → select a branch → Run (requires this
   branch to contain the workflow change; `workflow_dispatch` is a trigger only once the file
   exists on the selected ref).
2. Expect: `rust-test` 4 Linux cells; `rust-wheel` **8** cells — 4 Linux on `ubicloud-standard-4`
   and 4 macOS on `avrea-macos-26-8-vcpu`. macOS job names show the abstract `macos-latest` name;
   each macOS cell runs "Check wheel link invariants (macOS)" and skips the Linux readelf step;
   Linux cells the inverse.
3. macOS cells must be non-blocking: a red macOS cell renders as a warning (continue-on-error),
   the job is not a merge blocker; Linux failures stay blocking.
4. Contrast check on a normal branch push/PR after merge: rust-wheel should expand to **4** cells
   (Linux only) — no matrix job with `macos-latest` in its name.
