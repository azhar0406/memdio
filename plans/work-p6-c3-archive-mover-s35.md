# Work — C3 archive mover tooling (s35, developer, NO MOVES EXECUTED)

Signed manifest: `plans/c3-archive-manifest.json` SHA-256
`bfa34125ea1b9e21083403c1a03da0902408e7b64243cfb276558dd0c805f1ab`
(6034 rows; KEEP LIVE 2717 / ARCHIVE CANDIDATE 3308 / DEFER/USER-GATED 9).
User order (decisions.md s35): before moving, any ARCHIVE row referenced from
`phase5-results/`, `scripts/`, `tests/`, `memdio-rs/`, `docs/`, root `*.md` is HELD;
then move the rest on LOCAL branch `phase6-archive`, pilot 100 first, then
`scripts/phase5_verify.sh` + link checker, FAIL=0 on live docs; NO PUSH until user sees diff stat.

**Task (this file): build + self-test a deterministic mover script. DO NOT execute any move,
do NOT create or switch branches, do NOT stage/commit/push, do NOT edit the manifest or any plans/ file.**
1. Write `scripts/c3_archive_move.py` (Python 3 stdlib only, deterministic):
   - Verify on every run: `sha256sum plans/c3-archive-manifest.json` equals the signed hash above;
     refuse (nonzero, clear message) otherwise. Never rewrite the manifest.
   - Select only rows with `disposition == "ARCHIVE CANDIDATE"` (skip KEEP LIVE and DEFER/USER-GATED).
   - Destination is the row's `destination` field (policy: flat `plans/archive/<basename>`).
     Abort before moving anything if any destination already exists (except the pre-existing
     `plans/archive/CONSOLIDATION-SUMMARY.md` must never be overwritten), if two rows share a
     destination, or if a source file is missing on disk.
   - Hold exclusion: read `plans/c3-external-refs-s35.json` (produced by the parallel external-refs
     task; schema: rows with `path` and hits/count; held = rows with count>0 or hits nonempty —
     inspect the actual JSON before coding and document the exact predicate). Exclude held rows
     from any move and list them as skipped. `--hold-json PATH` option; for `--apply` require the
     hold file to exist; for dry-run if absent print a clear warning and treat 0 held (exit 0 only
     in dry-run).
   - Modes: `--dry-run` (DEFAULT; must not mutate anything), `--apply --limit N` (pilot 100),
     `--apply --all`. Deterministic order: sort selected rows by `path` ascending.
   - `--apply` requires current git branch == `phase6-archive` (refuse otherwise).
   - Tracked rows (`tracked == true`) moved with `git mv`; untracked (`tracked == false`) with
     `mv` (create `plans/archive/` if missing). Stop on first error, print counts so far.
   - Print a machine-readable summary (JSON line or table): rows_archive, held_skipped, eligible,
     planned, executed, first/last path, errors. Optional `--log PATH` appends the summary to a
     JSON file (default under `/home/node/tmp/opencode/`).
   - Safe defaults: no overwrite, refuse `--limit 0`, refuse if `plans/archive/CONSOLIDATION-SUMMARY.md`
     would be touched, no commit/push.
2. Acceptance for THIS task (run and record exact outputs in report):
   - `python3 -m py_compile scripts/c3_archive_move.py` OK.
   - `python3 scripts/c3_archive_move.py --dry-run` (current branch `phase5-parity`) exits 0 in
     dry-run (no branch-move guard in dry-run), prints counts: archive rows 3308, held per the
     predicate (or 0 held + warning if hold JSON absent), eligible, 0 executed.
   - `git status --porcelain -- plans` and `git branch --show-current` unchanged by the dry-run;
     `plans/archive/` still contains only `CONSOLIDATION-SUMMARY.md`.
   - Show the guard works: a bounded self-test on a temp fixture (e.g., under
     `/home/node/tmp/opencode/c3-mover-test/`) proving tracked/untracked move, refusal on sha
     mismatch, refusal on existing destination, and held-row exclusion — without touching the repo.
3. Write `plans/work-p6-c3-archive-mover-s35-result.md` (<=80 lines): files, exact dry-run counts,
   predicates, verification commands + outputs, and explicit "NO MOVES EXECUTED".
4. Report done with one-line summary and that report as detail file.

Rules: English only. Never push. Never edit plans/archive/CONSOLIDATION-SUMMARY.md or the manifest.
