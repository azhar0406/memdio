# Report — Phase 6 C3 link checker, `strict` + `archive-warn` (s34, developer B)

**Task:** `plans/work-p6-c3-link-checker-fix-s34.md` (fix of reviewer `bc2c64bc`'s CHANGES_REQUESTED in
`plans/review-p6-c3-link-checker-v2-s34.md`). **Report:** `plans/report-p6-c3-link-checker-s34.md`.
**New deliverables:** `scripts/c3_link_gate.py`, `tests/test_c3_link_gate.py`, plus test-run outputs under
`/home/node/tmp/opencode/c3-link-gate-review-s34/` (`strict.json`, `archive-warn.json`). The sanctioned parser
`scripts/check_relative_links.py` was **imported**, not re-implemented or edited; its tests were not touched.

## Design
- `--root` defaults to `git rev-parse --show-toplevel`; read-only; deterministic (no clock/random input).
- Modes (`--help` documents both + exit codes, exit 0 on `--help`):
  - **strict**: exit 0 iff no FAIL and no WARN; else 2.
  - **archive-warn**: per the user ruling — live (non-archive) docs must have `FAIL=0`. Broken links in files
    classified `ARCHIVE CANDIDATE` by `--manifest`, or under `plans/archive/`, are **downgraded** to allowed
    archive WARNs. Native (sanctioned) warnings are **attributed by source** like FAILs: a native WARN in an
    archive source (manifest `ARCHIVE CANDIDATE` or physical `plans/archive/`) is an allowed archive WARN; a
    native WARN in a live source is a live WARN. Exit 0 iff live `FAIL=0`. Precedence: physical `plans/archive/`
    path wins over any manifest disposition. Prints `live_fail`, `live_warn`, `archive_downgraded_warn`,
    `archive_native_warn`, plus totals OK/WARN/FAIL.
- Optional `--manifest`: it is **not required** for `archive-warn`. When present, rows classified
  `ARCHIVE CANDIDATE` are downgraded; when absent/unreadable, those rows are *not* downgraded and broken
  non-physical-archive links remain live FAILs, while physical `plans/archive/` handling still applies.
- Optional `--json <path>` writes the full report (counts + broken/downgraded lists).

## Test results
Command (with the `TMPDIR` override required by this environment — the default pytest tmp dir is owned by root
and the bare command errored in the reviewer's env):
```bash
mkdir -p /home/node/tmp/opencode/c3-link-gate-review-s34/tmp
TMPDIR=/home/node/tmp/opencode/c3-link-gate-review-s34/tmp PATH="$PWD/.venv/bin:$PATH" \
  .venv/bin/python -m pytest -q tests/test_c3_link_gate.py
```
→ **14 passed** (temp fixtures only; script loaded by absolute path). Cases: strict passes clean; strict fails
on WARN; strict fails on FAIL; archive-warn exits 0 when only archive-classified links broken; archive-warn exits
nonzero when a live doc has FAIL; manifest classification keeps `KEEP LIVE` live; already-archived path downgraded
by path precedence; absent manifest → all live; native WARN in a live source is a live WARN; native WARN in a
manifest-ARCHIVE CANDIDATE source is an allowed archive WARN; native WARN in a physical `plans/archive/` source is
an allowed archive WARN; native WARN + downgraded-FAIL accounting; live FAIL fails even with an archive-native WARN.
(The native-WARN fixtures use link targets that resolve into the sanctioned `docs/history/legacy-plans/` directory
so the parser emits a genuine WARN rather than a FAIL; see `is_warn_dir` in the parser.)

## Acceptance runs (recorded, truthfully)
```bash
$ python3 -m py_compile scripts/c3_link_gate.py                      # OK
$ python3 scripts/c3_link_gate.py --root . --mode strict --json .../strict.json
Scanned 7614 Markdown files, 986 relative link(s). OK=594  WARN=0  FAIL=392                       exit=2
$ python3 scripts/c3_link_gate.py --root . --mode archive-warn --manifest plans/c3-archive-manifest.json --json .../archive-warn.json
Scanned 7614 Markdown files, 986 relative link(s). OK=594  WARN=6  FAIL=386
live_fail=386  live_warn=0  archive_downgraded_warn=6  archive_native_warn=0                        exit=2
$ python3 scripts/c3_link_gate.py --root . --mode archive-warn     # WITHOUT --manifest
Scanned 7614 Markdown files, 986 relative link(s). OK=594  WARN=0  FAIL=392
live_fail=392  live_warn=0  archive_downgraded_warn=0  archive_native_warn=0                        exit=2
```
- `strict.json` (sha256 `26e8256d…`): mode strict, ok=594, warn=0, fail=392.
- `archive-warn.json` (sha256 `32556036…`): mode archive-warn, ok=594, warn=6, fail=386, live_fail=386,
  live_warn=0, archive_downgraded_warn=6, archive_native_warn=0, manifest_rows=6021. The 6 downgraded sources are
  all confirmed `ARCHIVE CANDIDATE` rows in the manifest.
- `archive_native_warn=0` on the real tree: no archive-source link resolves into the sanctioned legacy directory,
  so there are no archive-native WARNs here (the attribution logic itself is covered by the passing unit tests).
- `--manifest` contract demonstrated: **with** it, 6 archive-classified links are downgraded (386 live + 6 downgraded
  = 392 broken); **without** it, all 392 broken links are live FAILs. The gate runs either way; the manifest only
  controls the downgrades.

## Hashes
- `scripts/c3_link_gate.py` sha256: `8ed5ef13332c19964d5b66d9ff99d85b7819791cb83bc6b4b9a1264d8c77842a`
- `plans/c3-archive-manifest.json` sha256: `a3d092574f06cbad2abbcf4cb09412b2edd7ae81ae0c1af766e5cca83c5e8e67`
  (unchanged from this run; read-only use). Counts drift as parallel s34 reports land (file count 7614 varies).

## Limitations
- The overall live/archive gate is **not green**: 386 live FAILs remain under the draft manifest (the README review
  flagged the same; e.g. `plans/work-p5-master-evidence-index-s24.md`, `plans/phase3-linux-targets.md`,
  `plans/phase3-wheel-matrix.md`, plus uncensused `.pytest-tmp`/`phase5-results` failures). `archive-warn` correctly
  returns nonzero. This does not reclassify files — that belongs to the classifier/link-gate owners.
- Counts drift as parallel s34 reports land (file count 7614 varies between runs).

## No-move confirmation
- `git status --porcelain -- plans | rg -v '^\?\?'` → empty (no tracked edit/move/delete of any plan; all plans/
  files are untracked additions). No renames/deletes.
- `plans/archive/` unchanged: still only the tracked `CONSOLIDATION-SUMMARY.md` (mtime 2025-12-16, unmodified).
  No stage/commit/push performed.
