# Task AC — macOS cells on every push (Avrea), plus workflow concurrency

Scope: `.github/workflows/ci.yml`, `.github/workflows/parity.yml`,
`.github/workflows/rust.yml`. Local commit only; nothing pushed, no tags, no
release.

## What changed

1. **Removed the macOS gating in parity.yml and rust.yml (Task Z / Task AB
   carry-over).**
   - Before (both files, inside the `os:` matrix key):
     ```yaml
     os: ${{ (github.event_name == 'workflow_dispatch' || (github.event_name == 'push' && (github.ref == 'refs/heads/main' || startsWith(github.ref, 'refs/tags/v')))) && fromJSON('["ubuntu-latest", "macos-latest"]') || fromJSON('["ubuntu-latest"]') }}
     ```
   - After:
     ```yaml
     os: ["ubuntu-latest", "macos-latest"]
     ```
   - The matrix `os` dimension is now a plain two-value list, so macOS cells run
     on **every** trigger the workflows have: push on all branches, every
     `pull_request`, `workflow_dispatch`, and tags.
   - `workflow_dispatch:` triggers are kept on parity.yml and rust.yml (ci.yml
     never had one and did not gain one).
   - Stale comments that described the old "main / v* tags only" gating were
     rewritten to describe the accepted every-trigger behaviour (parity.yml
     matrix comment and header note for os mapping; rust.yml header block and
     matrix comment).

2. **Kept runs-on exactly as-is** (no concrete-label change):
   - `ubuntu-latest`  -> `ubicloud-standard-4`
   - `macos-latest`   -> `avrea-macos-26-8-vcpu`
   - parity.yml:37 and rust.yml:82 still use the same conditional expression;
     ci.yml / rust-test still use the literal `ubicloud-standard-4`.
   - No `-latest` or `macos-27` label is used in any `runs-on:`. `ubuntu-latest`
     and `macos-latest` appear only as abstract matrix values / in expressions.

3. **macOS cells stay non-blocking (not required).**
   Both cross-platform jobs keep:
   ```yaml
   continue-on-error: ${{ matrix.os == 'macos-latest' }}
   ```
   keyed to the abstract matrix value, so a macOS cell failure does not fail the
   workflow.

4. **Workflow-level concurrency added to all three workflows.**
   ci.yml, parity.yml and rust.yml each now have a workflow-level block (placed
   directly after the `on:` block; none of them had a pre-existing `concurrency`,
   so nothing needed merging):
   ```yaml
   concurrency:
     group: ${{ github.workflow }}-${{ github.ref }}
     cancel-in-progress: ${{ github.ref_type == 'branch' && github.ref != 'refs/heads/main' }}
   ```
   Result: superseded branch / PR runs in the same group are cancelled;
   runs on `refs/heads/main` and on tags (`ref_type == 'tag'`, so the expression
   is false) are never cancelled.

5. **Condition audit (`if:` / step conditions) — matrix comparisons.**
   All OS-sensitive conditions compare the **abstract** matrix value:
   - parity.yml:141 `if: matrix.os == 'ubuntu-latest' && matrix.python-version == '3.11' && matrix.rust == '0'` (native-required red leg) — abstract, correct.
   - parity.yml:220 `if: failure()` and parity.yml:230 `if: always()` — no matrix comparison, correct.
   - rust.yml:176 `if: matrix.os == 'ubuntu-latest'` (Linux link-invariant check) — abstract, correct.
   - rust.yml:220 `if: matrix.os == 'macos-latest'` (macOS link-invariant check) — abstract, correct.
   - ci.yml: no `if:` in any step.
   No condition compares a concrete runner label (`ubicloud-standard-4`,
   `avrea-*`) and no `runner.os` is used for matrix gating. **Zero fixes
   needed; no pre-existing wrong conditions found**, so nothing unrelated was
   touched.

6. **Pins / permissions / interpolation unchanged.**
   - All `uses:` are pinned to their existing 40-char SHAs:
     checkout `11d5960a...`, setup-python `a26af69b...`, dtolnay/rust-toolchain
     `e3de266d...`, upload-artifact `ea165f8d...`.
   - All three workflows: `permissions: contents: read`.
   - No secrets referenced; no `${{ }}` interpolation inside any `run:` block
     (matrix values are passed via `env:` and consumed as shell variables).

## Cell count

Counted mechanically from the parsed YAML matrices (per push, all triggers):

| Workflow | full matrix cells | macOS cells |
|---|---|---|
| parity.yml (`os` 2 x `python-version` 4 x `rust` 2) | 16 | **8** |
| rust.yml `rust-wheel` (`os` 2 x `python-version` 4) | 8 | **4** |
| rust.yml `rust-test` (ubuntu only, 4 Python versions) | 4 | 0 |
| ci.yml (ubuntu only) | 3 | 0 |
| **per push total (macOS)** | | **12** |

- parity.yml: 8 macOS cells per push.
- rust.yml: 4 macOS cells per push.
- Combined: **12 macOS cells per push** (previously 0 on branch pushes/PRs).

## Cost per push — ESTIMATE ONLY

$0.08 / minute per Avrea macOS runner minute, as given for this task.

- **Cell-minutes are unmeasured.** The table below is a *scenario band*, not a
  measurement of runtime.
- Estimated cost per push = 12 cells x minutes-per-cell x $0.08/min.

| Assumed minutes per cell (UNMEASURED) | Estimated cost per push |
|---|---|
| 10 min | 12 x 10 x 0.08 = **$9.60** |
| 15 min | 12 x 15 x 0.08 = **$14.40** |
| 20 min | 12 x 20 x 0.08 = **$19.20** |
| 30 min | 12 x 30 x 0.08 = **$28.80** |

**ESTIMATE**: with an unmeasured 15 min per cell this is roughly **$14.40 per
push**; the real figure depends on measured macOS cell duration. Multiply by the
number of pushes per day to get the daily Avrea spend.

## One-time GitHub user setting (manual, not in this commit)

Settings -> Actions -> General -> **Require approval for all external
contributors**.

This stops fork-PR authors from triggering the now-unconditional 12 Avrea macOS
cells on their own pushes without maintainer approval. Repository settings are
not file state, so this cannot be done by this commit.

## Verification

- `git show --stat HEAD` — only the three workflow files + this plan file.
- `rg` concurrency lines — present exactly once at workflow level in all three.
- `python3 -c yaml.safe_load` — all three parse; `concurrency.group` and
  `cancel-in-progress` read back as the strings above; `matrix.os` is a plain
  list in parity.yml and rust.yml.
- `zizmor .github/workflows/ci.yml .github/workflows/parity.yml .github/workflows/rust.yml`
  — **0 findings**.
- `actionlint` — **unavailable** on this host (not installed; `uvx` has no cached
  copy and the network is disabled), so no diagnostics to compare. No custom
  runner-label notes exist to diff against.
