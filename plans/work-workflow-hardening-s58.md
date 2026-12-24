# Task S: workflow hardening + Ubicloud (local commit only)

Branch `phase6-archive`, base HEAD `f336751`. Changed files: `.github/workflows/{ci,parity,rust}.yml` and this note. No push, no tags, no unrelated files staged.

## Changes per file

### `.github/workflows/ci.yml`
- Workflow-level `permissions: { contents: read }`.
- `test` job: `runs-on: ubuntu-latest` -> `ubicloud-standard-4`.
- `actions/checkout@v4` and `actions/setup-python@v5` pinned to 40-hex SHAs (comments keep old refs); checkout `persist-credentials: false`.
- No `run:` step contained `${{ ... }}`; no env move needed.

### `.github/workflows/rust.yml`
- Workflow-level `permissions: { contents: read }`.
- `rust-test`: `runs-on: ubuntu-latest` -> `ubicloud-standard-4`.
- `rust-wheel` matrix: `os: [ubuntu-latest, macos-latest]` -> `[ubicloud-standard-4, macos-latest]`; macOS cell left on GitHub macOS runner.
- Pinned checkout, setup-python, and dtolnay/rust-toolchain (to the commit ref `stable` points at); checkout `persist-credentials: false`.
- Moved expressions out of `run:` scripts into step `env:`:
  - `MATRIX_PYTHON_VERSION` for the python-guard and wheel-tag steps.
  - `PYTHON_INTERPRETER` for the wheel build step.
- Test commands and timeouts unchanged (there were no timeouts in this file).

### `.github/workflows/parity.yml`
- Workflow-level `permissions: { contents: read }`.
- Matrix `os: [ubuntu-latest, macos-latest]` -> `[ubicloud-standard-4, macos-latest]` (the checked-in file still had `ubuntu-latest`, contrary to the task's "already does this for ubuntu"), and the ubuntu-only Native-required gate condition updated to `ubicloud-standard-4`.
- `continue-on-error: ${{ matrix.os == 'macos-latest' }}` kept unchanged.
- Pinned checkout, setup-python, dtolnay/rust-toolchain, and upload-artifact; checkout `persist-credentials: false`.
- Moved `matrix.python-version` and the python-guard output expression out of `run:` scripts into `MATRIX_PYTHON_VERSION` / `PYTHON_INTERPRETER` env vars.
- Test commands and timeouts unchanged.

Runner size: all Linux cells use `ubicloud-standard-4` (4 vCPU); the Rust build/wheel jobs compile the crate and maturin wheels, and ci.yml runs a 3-Python matrix, so `-2` was not chosen (no cost/parallelism data justified downsizing).

## SHA table (each resolved with `git ls-remote`; no SHA from memory)

| Action | Old ref | Pinned 40-char SHA | How verified |
|---|---|---|---|
| actions/checkout | v4 | `11d5960a326750d5838078e36cf38b85af677262` | `git ls-remote https://github.com/actions/checkout refs/tags/v4` |
| actions/setup-python | v5 | `a26af69be951a213d495a4c3e4e4022e16d87065` | `git ls-remote https://github.com/actions/setup-python refs/tags/v5` |
| actions/upload-artifact | v4 | `ea165f8d65b6e75b540449e92b4886f43607fa02` | `git ls-remote https://github.com/actions/upload-artifact refs/tags/v4` |
| dtolnay/rust-toolchain | stable | `e3de266d830a87de7ef0d2a8fd0427848d6e58f1` | `git ls-remote https://github.com/dtolnay/rust-toolchain refs/heads/stable` |

Raw ls-remote output is in the session evidence (`/home/node/tmp/opencode/task-s-evidence/`). Tag refs resolved directly (no peeled `^{}` line returned).

## Verification

- Python YAML parse (`yaml.safe_load` over `.github/workflows/*.yml`, PyYAML 6.0.5): rc=0 before and after.
- Expression check: script walking every `run:` step found no remaining `${{ ... }}`.
- Secrets scan: `rg -n "secrets|pull_request_target|workflow_run" .github/workflows/*.yml` -> no matches. No secrets, `pull_request_target`, or `workflow_run` used in any workflow.
- zizmor 1.33.1 (temp venv, `zizmor .`, repo root; also scans `.pre-commit-config.yaml`):
  - BEFORE: rc=13, `36 findings (12 suppressed, 5 unsafe fixes): 2 informational, 0 low, 9 medium, 13 high` (visible: unpinned-uses errors, `excessive-permissions` warnings, `artipacked` warnings, 2 `template-injection` info). Full output: `task-s-evidence/zizmor-before.txt`.
  - AFTER: rc=0, `No findings to report. Good job! (7 suppressed)`. Workflow findings are all resolved; the 7 suppressed entries are pre-existing suppressed entries in the repo (not in the three workflows) and were not touched or hidden by this change. Full output: `task-s-evidence/zizmor-after.txt`.
  - Note: the after run also includes checkout `persist-credentials: false`, which cleared the `artipacked` warnings without suppressing anything.
- actionlint: not installed (`command -v actionlint` rc=1); could not run it. Not installed as part of this task.

## macOS Parity cells - options (NOT chosen here)

- (a) macOS only on push to main/tags and `workflow_dispatch`: cuts macOS matrix usage on PRs (saves cost/queue time and avoids frequent "not acquired" noise); cost: PRs no longer get macOS parity signal before merge, so a macOS-only regression can land and be caught later.
- (b) Fewer Python versions on macOS (e.g. one or two instead of 3.11-3.14): keeps a macOS signal on every PR while reducing runner load; cost: reduced coverage of Python minor-specific macOS behavior, and the matrix no longer exercises every supported version on that OS.
- (c) Unchanged: keeps current coverage and the existing `continue-on-error` for macOS; cost: continues spending GitHub macOS minutes and can still show flaky/non-acquired macOS cells on PRs.

## Optional (note only, NOT added): dependabot.yml

```yaml
version: 2
updates:
  - package-ecosystem: github-actions
    directory: /
    schedule:
      interval: weekly
```
Would propose SHA bumps for the pinned actions; left out of the repo per task scope.

## Evidence files

- `/home/node/tmp/opencode/task-s-evidence/workflows-before/` (pre-change copies)
- `/home/node/tmp/opencode/task-s-evidence/zizmor-before.txt`
- `/home/node/tmp/opencode/task-s-evidence/zizmor-after.txt`
- `/home/node/tmp/opencode/task-s-notes.md`
