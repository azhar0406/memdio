# Independent gate review: C3 archive mover (s38)

Scope: `plans/work-p6-c3-archive-mover-s35.md`, its result report,
`scripts/c3_archive_move.py` (223 lines). Read-only; only a temp fixture
under `/home/node/tmp/opencode/c3-mover-test-gate-s38/` (made and deleted
here) was mutated. No repo moves, branch switch, stage/commit/push.

**Verdict: CHANGES_REQUESTED** — every gate item passes, but the
pilot-then-remainder flow (decisions.md s35) is blocked by one flaw.

## Required fix (1)

**Sequential runs impossible: after a pilot, any next run dies.**
`preflight()` (l.81-82) dies on missing source unconditionally, so after
`--apply --limit 100` the moved rows' sources are gone and Stage 2's
`--apply --all` (postmove-checks s38) aborts before moving anything.
Reproduced in fixture: `--limit 1` (executed=1), then `--apply --all` ->
rc1 `ERROR: source missing on disk:
plans/phase5-c16-truncation-companion-draft-s24.md`.
Fix: when source is missing **and** the signed destination already
exists, treat the row as already-moved (skip; add `already_moved` to the
summary); keep aborting when source and destination are both missing.
The manifest is SHA-pinned, so a present signed destination proves the
row was moved by this tool.## Gate items — all verified PASS

1. SHA guard l.28-37 vs `bfa34125…f1ab`; tampered manifest -> rc1
   "manifest sha mismatch"; manifest never rewritten.
2. Only `disposition == "ARCHIVE CANDIDATE"` (l.63): rows_archive=3308.
3. Destinations must live under `plans/archive/` (l.89-91 abort).
4. Preflight aborts before any mutation on: missing source; destination
   collision between rows; destination already exists (source present);
   protected `CONSOLIDATION-SUMMARY.md` destination; `--limit <= 0`.
   Each rc1 with named reason.
5. Hold predicate `count>0 or hits nonempty` (l.55-57) matches
   `plans/c3-external-refs-s35.json`: independent recount 279 held /
   3029 eligible = mover dry-run output (3308/279/3029/3029 planned/0
   executed; first `plans/phase5-c16-…s24.md`, last
   `plans/work-phase6-c1-…fix2-s24.md`). Absent hold file: dry-run warns
   + 0 held, apply refuses.
6. `--dry-run` default (l.171): repo git status byte-equal before/after,
   branch unchanged, `plans/archive/` only CONSOLIDATION-SUMMARY.md;
   fixture dry-run touched 0 files (explicit `--log` excluded).
7. `--apply` requires branch `phase6-archive` (l.187-190): wrong branch
   rc1; detached HEAD refuses safely.
8. tracked -> `git mv` (staged `R` verified); untracked ->
   `shutil.move`-style `shutil.move`, unstaged (verified; 18 untracked
   eligible rows exist). Stop on first error with counts so far.
9. Deterministic: sort by `path` (l.64); pilot = first N of sorted set.
10. No commit/push (only `git mv` + `git rev-parse`); py_compile OK.

## Minor notes (not blocking)

a. No independent `basename(destination)==basename(path)` check; dest is
   only required under `plans/archive/`. Safe here (SHA-pinned manifest is
   flat-basename for all 3308 rows), but cheap defense-in-depth.
b. Wording: report says the log is "(apply only)"; explicit `--log` also
   writes on dry-run (l.213-214). `select_rows(manifest, held)` ignores
   `held` (filtering is in preflight) — cosmetic.

Re-approval after fix (1) can be static: preflight re-inspect, `--dry-run`, two-run fixture rerun.
