# Work — C3 external-reference hold search for ARCHIVE rows (s35, developer)

User signed manifest `bfa34125ea1b9e21083403c1a03da0902408e7b64243cfb276558dd0c805f1ab` (2026-12-19) and ordered:
BEFORE any move, search every ARCHIVE row's path and basename in `phase5-results/`, `scripts/`, `tests/`,
`memdio-rs/`, `docs/` and all root `*.md`. Any ARCHIVE row found in those locations MUST NOT be moved; list them.
Then execute the rest on local branch `phase6-archive`, pilot 100 files first, then `scripts/phase5_verify.sh`
and the link checker, FAIL=0 on live docs. No push until user sees diff stat.

**Task (this file): build + run the hold search; NO file moves yet, no git mv, no branch switch, no stage/commit.**
1. Write `scripts/c3_external_refs.py` (stdlib Python, deterministic):
   - Input: signed manifest `plans/c3-archive-manifest.json`; take only rows with disposition `ARCHIVE CANDIDATE`
     (3308 rows; exclude KEEP LIVE / DEFER).
   - Search roots: every regular file recursively under `phase5-results/`, `scripts/`, `tests/`, `memdio-rs/`,
     `docs/`, plus root-level `*.md` files (`ls *.md` at repo root, no recursion). Skip `.git`, `__pycache__`,
     binary/unreadable files (report skipped count). Exclude the scanner's own new output files from scanning if
     they land in scripts/`? Outputs go in plans/ (not a search root) or /home/node/tmp; do not place outputs
     under scripts/tests/docs/etc.
   - Match BOTH a row's repo-relative path (`plans/<name>`) and its basename (`<name>`) with boundary-aware
     matching: a basename hit must not be a substring of a longer filename (for example `work-x.md` must not match
     `my-work-x.md` or `work-x.md.bak`); path hit must not be embedded in a longer path/token. Handle markdown
     links (`./name`, `plans/name`), backticks/quotes, and `scripts/` paths. Report exact `file:line` hits plus a
     match kind (path|basename) and the matched token; include every file where found.
   - Output: `plans/c3-external-refs-s35.json` (rows: path, disposition, hits[{file,line,kind,token}], count)
     and `plans/c3-external-hold-list-s35.md` (<=200 lines: counts, roots scanned, and each held ARCHIVE row path
     with its hit locations). Also write the concise report `plans/work-p6-c3-external-refs-s35-result.md` with
     method, counts (archive rows searched, rows held, rows eligible to move, total hits), skipped/binary notes,
     and exact verification commands.
2. Acceptance (run and record exact outputs):
   - `python3 -m py_compile scripts/c3_external_refs.py` OK.
   - `python3 scripts/c3_external_refs.py` runs cleanly; JSON parses; `rows_searched == 3308`.
   - Independent spot-check ≥10 held rows (including boundary cases) and ≥5 non-held archive rows confirmed by
     `rg -n -m 5 --max-columns 200 '<basename>' <roots>` (or Python verify) to show no false positives/negatives.
   - Confirm 0 moves: `git status --porcelain -- plans` unchanged except the new output files; `plans/archive/`
     still only `CONSOLIDATION-SUMMARY.md`.
3. Report done with exact counts, output paths, and verification summary. No moves, no stage/commit/push. No secrets.
