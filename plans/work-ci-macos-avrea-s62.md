# Work CI macOS Avrea — S62

## What changed

### `.github/workflows/parity.yml`

1. **`runs-on`** changed from `${{ matrix.os }}` to:
   ```
   ${{ matrix.os == 'ubuntu-latest' && 'ubicloud-standard-4' || 'avrea-macos-26-8-vcpu' }}
   ```
   Matrix `os` values changed from `[ubicloud-standard-4, macos-latest]` to
   `[ubuntu-latest, macos-latest]` (abstract labels), with the `runs-on`
   expression mapping them to concrete runner labels. Only
   `avrea-macos-26-8-vcpu` is used for macOS — never `-latest` or `macos-27`.

2. **`continue-on-error`** kept as `${{ matrix.os == 'macos-latest' }}` —
   macOS cells remain non-blocking.

3. **macOS gating via dynamic matrix `os` dimension**:
   ```yaml
   os: ${{ (github.event_name == 'workflow_dispatch'
           || (github.event_name == 'push'
               && (github.ref == 'refs/heads/main'
                   || startsWith(github.ref, 'refs/tags/v'))))
         && fromJSON('["ubuntu-latest", "macos-latest"]')
         || fromJSON('["ubuntu-latest"]') }}
   ```
   - Push to `main` or `v*` tag → both Linux and macOS cells run.
   - `workflow_dispatch` → both Linux and macOS cells run.
   - Branch pushes (non-main) and pull requests → Linux cells only.

   A job-level `if:` was rejected because the `matrix` context is not
   available there (actionlint error). The dynamic `os` dimension uses only
   the `github` context, which is valid at the matrix level.

4. Header comment updated to reflect new runner labels.

### `.github/workflows/rust.yml` — NOT changed

Contains macOS cells in the `rust-wheel` job:
- Line 74: `os: [ubicloud-standard-4, macos-latest]` — uses `macos-latest`
  (public GitHub runner), not an Avrea cell. Runs on all push/PR events.
- Steps 189–238: macOS-specific wheel link-invariant checks (`runner.os == 'macOS'`).

### `.github/workflows/ci.yml` — NOT changed

No macOS cells. Single job `test` runs on `ubicloud-standard-4` (Linux only).

## Estimated cost per full macOS run

**ESTIMATE** — assumes the following (not measured):

| Parameter | Assumed value |
|---|---|
| macOS cells per run | 4 Python × 2 rust = 8 cells |
| Minutes per cell | 15 min (setup + maturin build + pytest) |
| Avrea rate | $0.08/min |

**Estimated cost = 8 cells × 15 min × $0.08/min = $9.60 per full macOS run.**

This is an upper-bound estimate; actual minutes may be lower. Linux cells
run on ubicloud-standard-4 at no Avrea cost.

**Red-leg gate:** the Native-required gate step's `if:` uses the abstract
`matrix.os == 'ubuntu-latest'` value (not the concrete runner label), so it
matches the ubuntu cell correctly under the new matrix.

## How to test with ONE manual workflow_dispatch

1. **Push** the commit to a branch (e.g. `phase6-archive`) — do NOT push to
   `main` or create a tag.
2. In the GitHub repo UI, go to **Actions → Parity**.
3. Click **Run workflow** (the `workflow_dispatch` trigger).
4. Select the branch you pushed to, then click **Run workflow** (green button).
5. **What to observe:**
   - The matrix should show **16 cells** (2 OS × 4 Python × 2 rust).
   - Linux cells (`ubicloud-standard-4`) should run and pass.
   - macOS cells (`avrea-macos-26-8-vcpu`) should run (non-blocking via
     `continue-on-error`); a macOS failure will not fail the workflow.
   - Confirm `runs-on` resolves to `avrea-macos-26-8-vcpu` in the job logs.
6. To verify the gating: trigger a **pull_request** or **branch push**
   (non-main). The matrix should show only **8 cells** (Linux only).

## Validation results

- **zizmor**: 0 findings on all three workflows (ci.yml, parity.yml, rust.yml).
- **actionlint**: 0 errors on parity.yml. (Pre-existing `runner-label`
  warnings on `ubicloud-standard-4` in ci.yml/rust.yml are expected — it is a
  custom self-hosted label not in actionlint's built-in list.)
