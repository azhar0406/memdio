# C7 gate-4 — P12 waiver record + citation scan + CI wheel check (s46-A)

**Task:** record the USER RULING waiving P12 confirmation, scan release-facing text for P12
citations, and check the captured parity-CI artifacts for macOS wheels.
**Mode:** append-only ruling + this report. No commits/push/tag/deletions, no U-items, no other
file touched. Date 2026-12-21 (scan window 06:45:33Z) · branch `phase6-archive` · HEAD `27f04b5`.

## 1. Ruling recorded

Appended `decisions.md:484-492` — section "**USER RULING — D-017 (2026-12-21, explicit): C7 gate 4
— P12-only waiver**" (next free D-number; file's existing ruling style followed, no prior entry
altered — `git diff -- decisions.md`: 9 insertions, 0 deletions). Content: P12
(`plans/evidence-index.md`) backing trees `.cao-tasks/20261205-phase0-resume/` and
`docs/history/artifacts-2026-12-11/` are unavailable (user searched this server and the Mac Mini
on 2026-12-21, no copy found); P12 confirmation is **waived** as a gate-4 condition; P12 must be
labeled "historical index, backing files unavailable, not verified" and must **not** be cited as
evidence anywhere; waiver covers **P12 only** — P7, P8, P11 still need sibling-review confirmation.
Gate-4 effect: P12 leg settled by ruling; gate 4 overall stays open until P7/P8/P11 review lands.

## 2. P12 / plans/evidence-index.md citation scan (release-facing text)

Commands (06:45Z, all rc 0 except noted): `rg -i -E "plans/evidence-index|\bP12\b"` over
`README.md` and every README variant (`profiling/`, `plans/`, `bench-results/`, `integrations/`,
`memdio-rs/`, `memorybench-provider/`), plus `docs/release*` (dir absent), CHANGELOG (absent),
`.github/` incl. all workflow YAML, `Dockerfile`, `docker-compose.yml`, `.dockerignore`.
**Result: ZERO citations found in any README or release-facing doc — none outside the index itself.**
Not edited. Non-release-facing internal mentions (for completeness, planning/evidence history only):
`plans/evidence-index.md:849` (self-reference), `plans/open-items-register.md:55` ("Evidence
indexes stale…"), `:64` ("C6 | CLOSED | P12: evidence index"), `plans/c3-archive-manifest.json:794`
and `:798`, `plans/c5-top-level-plan-inventory-s40.tsv:22`, `plans/.tmp-d10-plans-state.json:1`,
`plans/archive/work-p6-c7-fix4-check-s-s26.md:110,121,123`, `plans/archive/work-p5-plans-toplevel-count-s26.md:47`,
`plans/archive/work-p6-docs-plan-check-b-s26.md:35`, plus copies inside the `phase5-results/source-snapshot-*`
frozen trees and historical `status.md` lines. These are plan/archive records, not release-facing
citations; any future citation must carry the D-017 label.

## 3. Parity CI run 50462900723 — are macOS wheels among the 16 artifacts?

- `gh auth status` → **rc 127** (`gh: command not found`); no live `gh run view`/`gh api` run,
  no token requested. Offline inspection of captured evidence only.
- `rg -i -c "whl|wheel|darwin|macosx" phase5-results/c13-parity-ci-run.json` → **rc 1, zero matches**
  (2026-12-21T06:45Z). Same scan over both Session-33 reviews: zero wheel hits.
- Per-cell structure in the JSON: each of the 16 cells carries `artifact_id` and
  `junit_archive_sha256`. In 15 cells `extracted_files` is exactly `junit.xml` +
  `pytest-logs/{rust-byte-parity, parity-pytest, golden-check}.log` (4 files; typical
  `archive_body_bytes: 3560`); the red-leg cell (index 8, `ubuntu-latest py3.11 rust=0`) carries
  **9** files — those four plus five negative/positive-control files (`red-leg-junit.xml`,
  `red-leg-negative-control.log`, `red-leg-locator.log`, `red-leg.log`,
  `red-leg-positive-control.log`) — and its archive is **6818 bytes** (s33 staging review `:28`;
  69 extracted files total, s33 final review `:22`; re-parsed 2026-12-21) — i.e. all 16 artifacts
  are per-cell **JUnit/pytest log archives, not wheels**.
- **Conclusion: NO macOS (macosx/darwin `.whl`) wheels are among the 16 captured artifacts** —
  verifiable offline. Whether additional (uncaptured) artifacts exist on the GitHub run beyond
  this recorded set: **needs-user** (requires authenticated `gh run view 50462900723 --json artifacts`).

## 4. Concurrent tree state (not mine)

Working tree also shows `M memdio-issues.md`, `M plans/evidence-index.md` (mtime 06:45 — a parallel
session appears to be applying the D-017 label), `M status.md`, and s45 gate-4 recheck files —
all pre-existing/parallel-session entries. My changes: `decisions.md` (+9) and this report only.
