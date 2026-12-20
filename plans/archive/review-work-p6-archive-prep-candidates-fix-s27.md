# Review — P6 archive prep candidates fix (s27)

**Verdict: APPROVED**

Reviewed: `plans/work-p6-archive-prep-candidates-fix-s27.md` (planning-only resolution of
`plans/review-work-p6-archive-prep-candidates-au-s26.md`, CHANGES_REQUESTED). Both
required changes are applied and every file fact reproduces.

## No required changes

## Verified

- **Item 1 (read-only statement):** §4 now reports raw `git status --porcelain` honestly
  (tracked-change lines + a large untracked set including the reports and itself) instead
  of claiming "only" the baseline, scopes the tracked list explicitly
  (`--untracked-files=no`), and states "no pre-existing file was modified; only this
  report was created" — the earlier "shows only" / "No file was created" /
  "only new artifact" contradictions are gone. The six-entry tracked list matches the
  state at capture (PARITY.md's later modification at 09:11Z postdates the 09:04:56Z
  capture; the live count is now 7, which is concurrent-authoring drift, not an error).
- **Item 2 (census scope):** §1 and §5 now define the census as capture-scoped (as of the
  original report's mtime 2026-12-17T17:09:45Z) and self-excluding, and list the
  later-created matches with live mtimes (all postdate the capture; the review lists the
  same ones), so they are not treated as omissions.
- **Four-file facts:** all four files reproduce live: 2,285 B/40 L/`152012a3…99ee`
  (tracked, clean), 5,709 B/29 L/`fffbd029…9353` (tracked, clean), 11,259 B/98 L/
  `ed754b8d…f046` (`??`), 1,252 B/27 L/`eac9e527…cd59` (`??`). All LF-terminated; the four
  input mtimes all precede the original report's mtime.
- Exclusions (`c3-archive-pairing-*` family, `plans/archive/CONSOLIDATION-SUMMARY.md`) hold
  under the stated both-tokens basename rule.
