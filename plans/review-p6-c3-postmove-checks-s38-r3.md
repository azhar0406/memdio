# Re-review r3: C3 post-move checks s38 (fix by developer 7957e5e8)

**Verdict: CHANGES_REQUESTED.** Required changes 2 and 3 are fully and
correctly addressed. Required change 1 is right in intent but the pasted
snippet does not work: it detects zero executed moves and can only ever
print `reconcile_ok executed_dests= 0` / exit 0.

## What is now correct (verified against the scripts and repo)

- Change 2: `plans/work-p6-c3-postmove-checks-s38.md:39-40` restores exact
  semantics and they match the code: `check_relative_links.py` exits 0 clean
  / 2 FAIL-or-WARN-under-`--strict` (docstring lines 14-15, `main()` exit at
  line 274, usage 3 at line 213); `c3_link_gate.py` 0/2 (`exit_code = 2 if
  ... else 0`, lines 223-225) with usage 3 (line 234); `--mode` is
  `required=True` (line 262) and `--manifest` is optional at parser level
  with missing/unreadable → empty disposition map (`load_manifest_
  dispositions`, lines 66-89); the attribution caveat matches the script's
  own note that a physical `plans/archive/` path takes precedence (line
  251). 0/2/3 kept for the gate. ✓
- Change 3: pre-move baseline `exit=2 OK=594 WARN=0 FAIL=392` restored
  (line 3, matches the `OK= WARN= FAIL=` output format at
  check_relative_links.py:232); Stage 1 is pilot-100 with
  phase5_verify.sh before the link checker, matching `decisions.md` s35
  (line 333+); Stage 2 uses `--apply --all` with a distinct
  `plans/after-final-link-report.json` and states the repeated checks plus
  re-running the reconciliation (lines 32-37). Mover claims verified: dry-run
  default, `--apply` requires branch `phase6-archive`, `--limit N`/`--all`,
  tracked→`git mv`, untracked→`mv` (c3_archive_move.py lines 12, 117-127,
  159-171, 190-192). ✓
- Change 1 skeleton: no longer iterates all 3308 rows; requires the signed
  `destination` (no invented fallback); checks destination prefix,
  basename preservation and source removal; prints `reconcile_failures` and
  exits 1. The wrong `??+M` wording is gone. ✓

## Blocker: the snippet is inert (line 14-20)

Empirical, run verbatim in the repo today: `exit=0`, `reconcile_ok
executed_dests= 0`, no error shown.

1. The snippet's `git ls-files --others --exclude-standard --name-only`
   uses `--name-only`, which is **not a git-ls-files option** (it belongs to
   `git diff`). Actual result: rc=129,
   `error: unknown option 'name-only'`, empty stdout — and the snippet never
   checks `returncode`, so the error is swallowed. Untracked moves (24 of
   the 3308 rows, where the mover uses plain `mv`) are therefore never
   reconciled. Fix: drop `--name-only` (plain `git ls-files --others
   --exclude-standard`), or use `git status --porcelain` and take `?? `
   entries; and `if r.returncode: print(r.stderr); sys.exit(1)`.
2. `s[0]=="R"` never matches: `git diff --name-status HEAD` prints rename
   scores — verified in a scratch repo: `R100<TAB>a.md<TAB>archive/a.md`.
   Fix: `s[0].startswith("R")`. Until then the 3284 tracked `git mv` moves
   are also invisible.
3. Once (1) is fixed, feeding ALL untracked paths into `exec_dest` makes
   every unrelated untracked file (82 exist today, including the link
   reports and this-doc era plans files) print `MOVED UNSIGNED` → the check
   can never pass. Fix: only treat a path as an executed move if it is a
   signed destination, or at least `plans/archive/`-prefixed; anything else
   untracked under `plans/archive/` that is NOT signed should still be
   `MOVED UNSIGNED`.
4. Review r2 asked for **nonzero exit on a missing executed record**: after
   a real `--apply --limit 100` the snippet must not report
   `executed_dests=0` as OK. Suggested: pass the expected executed count (or
   read the mover's `--log` JSON summary `executed` field, which the mover
   already writes) and fail when `len(exec_dest) < expected`.
