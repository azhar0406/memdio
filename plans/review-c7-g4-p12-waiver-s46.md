# Review: C7 gate-4 P12 waiver record — s46-G stream A

## Verdict: CHANGES_REQUESTED

D-017 itself is correctly append-only and substantively exact. The citation scan
and no-wheel conclusion also pass. One sentence in the CI evidence description
is false for the captured red-leg cell and must be corrected.

Review UTC: 2026-12-21T07:04:18Z–07:05:03Z. HEAD:
`27f04b542db2f4f19d0581036f00d34c14fad7a8`. Only the two assigned review files
were written in this task; no input edit, commit, push, or U-item.

## RC1 — Correct the “each of the 16 cells” extracted-files claim

`plans/work-c7-g4-p12-waiver-s46.md:42-45` says **each** cell has
`extracted_files = junit.xml + pytest-logs/{rust-byte-parity,parity-pytest,
golden-check}.log`. Independent parsing of
`phase5-results/c13-parity-ci-run.json` found 15 cells with exactly those four
files, but cell index 8 (`ubuntu-latest py3.11 rust=0`) has **nine** files: the
same four plus `red-leg-junit.xml`, `red-leg-negative-control.log`,
`red-leg-locator.log`, `red-leg.log`, and `red-leg-positive-control.log`.
Its archive is 6818 bytes, not the cited ~3.5 KB example.

This exception is already documented at
`plans/review-c13-parity-ci-run-50462900723-s33.md:28` and agrees with the final
review's 69-extracted-file total. Required fix: qualify the sentence as “15
cells have exactly these four; the red-leg cell has these plus five negative/
positive-control files.” Retain the supported conclusion that all 16 artifacts
are JUnit/log archives and none is a wheel.

## Independently verified acceptable evidence

- `git diff --numstat -- decisions.md` -> **9 insertions, 0 deletions**. The
  only hunk appends D-017 after prior line 480; all prior entries are untouched.
  D-017 names both unavailable backing trees, the user's 2026-12-21 server/Mac
  Mini search, the P12-only gate-4 waiver, the exact historical/not-verified
  label, the prohibition on citing P12 as evidence, and the continuing P7/P8/P11
  sibling-review requirement. This matches the ruling in substance.
- Corrected independent citation scan (the first attempt accidentally used
  `rg -E`, which interpreted the regex as an encoding; rerun used `rg -e`):
  `rg -n -i -e 'plans/evidence-index|\bP12\b'` over all README/CHANGELOG,
  `.github`, Docker, `docs/release*`, and `docs/releases` paths returned **rc 1,
  zero matches**. `docs/release` and both CHANGELOG names are absent;
  `docs/releases/phase0` exists and also returned zero matches. Spot checks of
  report lines 28-33 found the cited internal references at
  `open-items-register.md:55,64`, `c3-archive-manifest.json:794,798`, and
  `c5-top-level-plan-inventory-s40.tsv:22`; these are not release-facing text.
- Independent JSON parser: 16 cells, 16 unique artifact ids, `junit_count=16`,
  `failure_artifacts=0`, zero `.whl`/`.dmg`/`.pkg` entries. Every cell has a
  `junit_archive_sha256`, root `junit.xml`, and the three named pytest logs;
  the red-leg extras are also XML/log files. Both Session-33 reviews confirm
  16 `junit-*` artifacts, valid ZIPs, 69 extracted files, and the red-leg extra
  files. `rg -i 'whl|wheel|darwin|macosx'` over the JSON and both reviews
  returned **rc 1**. The offline no-macOS-wheel conclusion is therefore sound.
- `gh auth status` returned **rc 127** with `gh: command not found`. The report
  correctly limits its conclusion to the captured set and labels any additional
  uncaptured remote artifacts **needs-user**, rather than claiming live API
  completeness.
- Report metadata: 54 lines/4047 B, mtime 06:46:12.776486684Z. Its stated
  06:45Z scan window and append-only scope are consistent with file mtimes and
  the diff. `git diff --check HEAD` returned **rc 0**.

P12 remains historical/not verified and must not be cited as evidence. This
review does not treat the waiver as evidence or close any non-P12 gate.

## r2 addendum — Verdict: APPROVED

The r1 CHANGES_REQUESTED verdict and evidence above are preserved as history.
RC1 is resolved; no further change is required in this stream.

Re-review UTC: 2026-12-21T07:11:21Z. HEAD remained `27f04b5`. The revised report
is 59 lines/4470 B, mtime 07:09:55.381554520Z.

- Mechanical reconstruction restored the r1 report exactly: **54 lines/4047 B**.
  Lines 1–41 and the conclusion/concurrent-state suffix are unchanged; only the
  per-cell evidence bullet was replaced.
- Independent JSON parsing confirmed **16 cells, 15 exact four-file cells, 69
  extracted files total**. Cell index 8 is `ubuntu-latest py3.11 rust=0`, has
  nine files and archive size **6818 B**, and its five extras are exactly the
  red-leg XML/log control files now listed at report lines 45-49.
- There remain **zero** `.whl`/`.dmg`/`.pkg` entries. The revised wording keeps
  the supported JUnit/log-archive and no-macOS-wheel conclusions and the
  needs-user boundary for uncaptured remote artifacts.
- `git diff --numstat -- decisions.md` remains **9/0**, with mtime unchanged at
  06:45:45.685485393Z. `git diff --check HEAD` returned **rc 0**. Only this
  review file was appended for stream A; no commit, push, U-item, or input edit.
