# Result — C3 external-reference hold search (s35)

Date: 2026-12-19. Agent: developer (worker). Scope: read-only hold search
only. NO moves, renames, deletes, staging, commits or pushes were done.

## Inputs

- Signed manifest: `plans/c3-archive-manifest.json`, sha256
  `bfa34125ea1b9e21083403c1a03da0902408e7b64243cfb276558dd0c805f1ab`
  (verified with `sha256sum`; matches the user-signed hash in the work spec).
- Rows used: `disposition == "ARCHIVE CANDIDATE"` only -> 3308 rows
  (KEEP LIVE 2717 and DEFER/USER-GATED 9 excluded). All row paths are
  single-component `plans/<name>`; basenames are unique across rows.

## Method

- Scanner: `scripts/c3_external_refs.py` (stdlib Python, deterministic:
  sorted walk, deduped hit sets, `sort_keys` JSON; reruns produce
  byte-identical output — verified).
- Search roots: every regular file (no symlink targets) recursively under
  `phase5-results/`, `scripts/`, `tests/`, `memdio-rs/`, `docs/`, plus
  root-level `*.md` (no recursion). Skipped dirs anywhere: `.git`,
  `__pycache__`. Outputs live in `plans/` (not a search root), so the
  scanner's own outputs cannot self-hit.
- Matching (boundary-aware): a maximal path-token run `[a-zA-Z0-9_.-/]+` is
  compared whole against each row path, and its final `/`-component against
  each row basename; a trailing run of `.`/`/` is stripped before compare
  (so `plans/x.md.` hits, `plans/x.md.bak` does not). A path hit is a whole
  token equal to `plans/<name>`; a basename hit is the whole final filename
  of a token (`docs/<name>`, `./<name>`, backticks/quotes/parens allowed) —
  never a fragment of a longer filename (`my-<name>.md`, `<name>.md.bak`,
  `<name>.md/x.md` all correctly do not hit). The 3 basenames containing
  odd chars (space / backtick-comma-colon) are scanned by substring with
  explicit prev/next boundary checks; path occurrences are matched first
  and covered basename occurrences are not double-counted.
- Binary detection: NUL byte in first 8 KiB -> skipped as binary. Files
  that pass the probe but fail strict UTF-8 are still scanned lossily
  (U+FFFD replacement) and counted separately, to avoid false negatives in
  text files. Only OS-unreadable files are fully skipped.
- Hit dedup: one entry per (file, line, kind, token).

## Counts

- ARCHIVE rows searched: **3308**
- Rows HELD (found in search roots): **279**
- Rows eligible to move: **3029**
- Total hits: **6234** (kind `path`: 3128, kind `basename`: 3106)
- Files scanned: **7869** (of which scanned lossily: 1 — root `status.md`,
  invalid UTF-8 bytes; its 28 boundary-valid hits are included in HELD)
- Skipped binary: **2554** (mostly `memdio-rs/target/**` fingerprints,
  `.rlib`, `.rmeta`, `kache` blobs; first 10 listed in JSON
  `skipped_examples`), skipped unreadable: **0**
- Hits per root: `phase5-results/` 6201 (chiefly
  `phase5-results/source-snapshot-final-s24/manifest.json` tree listings
  and `git-status-porcelain.txt`), root `status.md` 28, `scripts/` 5
  (`c3_classify_plans.py:661/664/665/666`, `phase5_verify.sh:8`).
  `tests/`, `memdio-rs/`, `docs/` and the other root `*.md`: 0 hits.
- Max hits for one row: 275 (`plans/phase3-abi3-decision.md`).

## Outputs

- `plans/c3-external-refs-s35.json` — all 3308 rows
  (`path`, `disposition`, `hits[{file,line,kind,token}]`, `count`) plus
  summary, manifest sha256/signature, skip lists.
- `plans/c3-external-hold-list-s35.md` — 159 lines (<=200): counts, roots,
  every held row path with hit locations (up to 3 shown, `(+N more)`).
- This file: `plans/work-p6-c3-external-refs-s35-result.md`.

## Verification (exact commands and results)

Run from the repo root:

1. `python3 -m py_compile scripts/c3_external_refs.py` -> exit 0.
2. `python3 scripts/c3_external_refs.py` -> exit 0 in ~3.6 s, prints:
   `files_scanned=7869 skipped_binary=2554 skipped_unreadable=0 scanned_lossy=1`
   `rows_searched=3308 rows_held=279 eligible=3029 total_hits=6234`
3. `python3 -c "import json; d=json.load(open('plans/c3-external-refs-s35.json')); assert d['rows_searched']==3308 and len(d['rows'])==3308; print('OK', d['rows_held'], d['rows_eligible_to_move'], d['total_hits'])"`
   -> `OK 279 3029 6234` (JSON parses; every output file exists).
4. `wc -l plans/c3-external-hold-list-s35.md` -> 159 (<= 200).
5. Determinism: scanner rerun -> `plans/c3-external-refs-s35.json`
   byte-identical (sha256 unchanged).
6. Spot-checks, 13 HELD rows (>=10), each confirmed by `sed -n <line>p` of
   the reported file plus `rg -n -m 5 --max-columns 200 -F '<token>' <file>`
   and an independent single-row boundary re-scan -> 13/13 pass. Includes
   boundary cases: `plans/.tmp-d10-plans-state.json` (hidden dotfile),
   `plans/review-d13-lazy-imports-20261212 2.md` and
   `plans/review-phase2-ci-fix-20261212 2.md` (basenames with a space),
   `phase5`-kind + `basename`-kind hits, rows referenced from
   `phase5-results/source-snapshot-final-s24/manifest.json`,
   `.../git-status-porcelain.txt:65`, `scripts/c3_classify_plans.py`,
   `scripts/phase5_verify.sh:8` and root `status.md`.
7. Boundary probes on `plans/phase3-abi3-decision.md` — correctly NO hit:
   `my-…md`, `…md.bak`, `x…md`, `…mdX`, `old-…md.`, `docs/plans/…md/x.md`,
   `plans/…md.bak`; correctly HIT: `(plans/…md)`, `` `…md` ``, `./…md`,
   `plans/…md.`
8. Spot-checks, 6 non-held ARCHIVE rows (random, seed 35):
   `rg -n --no-ignore --hidden -g '!.git' -g '!**/__pycache__/**' -F '<basename>' phase5-results scripts tests memdio-rs docs *.md`
   -> no boundary-valid occurrence anywhere (6/6 clean, no false
   negatives): `plans/work-p5-c5-l10-19-by-s26.md`,
   `plans/work-p5-c14-l136-180-co-s26.md`,
   `plans/review-work-p5-c7-status-fix-s25.md`,
   `plans/work-p5-c14-l260-275-sn-s26.md`, `plans/review-work-p5-greps-s26.md`,
   `plans/work-p5-c13-absent-evidence-sl-s26.md`.
9. `git status --porcelain` -> no ` D` or `R` entries (0 moves, 0
   deletions). `plans/` gained only the new output files
   (`c3-external-refs-s35.json`, `c3-external-hold-list-s35.md`, this file);
   `scripts/` gained only `c3_external_refs.py` (untracked, unstaged).
   (`plans/review-p6-c3-postmove-checks-s38.md` also appeared mid-session —
   another session's file, untouched by this task.)
10. `ls -A plans/archive/` -> only `CONSOLIDATION-SUMMARY.md` (unchanged).
11. `sha256sum plans/c3-archive-manifest.json` ->
    `bfa34125ea1b9e21083403c1a03da0902408e7b64243cfb276558dd0c805f1ab`
    (equals the signed manifest hash in the work order).

## Interpretation for the next step

279 ARCHIVE rows are found inside the searched locations and MUST NOT be
moved until their external references are dealt with; 3029 rows have no
external reference in `phase5-results/`, `scripts/`, `tests/`, `memdio-rs/`,
`docs/` or root `*.md`. Per the user order, the pilot-100 move, the
`phase6-archive` branch work, `scripts/phase5_verify.sh`, the link checker
and the diff-stat review are the NEXT step and were not started here.
