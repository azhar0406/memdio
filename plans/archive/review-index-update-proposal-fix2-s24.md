# Review — Phase 5 INDEX update proposal FIX2 (s24)

**Verdict: CHANGES_REQUESTED.** The correction memo addresses all four required changes of the prior
review, and ~51 checks reproduce live — but one "verified source fact" in its own §0 table is wrong
(the final headers' mtime). One-line fix.

## All four RCs are addressed and verify

- **RC1 (complete, consistent INDEX edits):** §1.1–§1.5 supply exact replacements for the live
  stale sections — L37–42 (redo/header list), L44–46 (not-green), L48–55 (missing summary),
  L65–70 (missing headers), L77–83 (next steps) — plus the tracking-status statement fix, and they
  map one-to-one onto the live `INDEX.md` (8,095 B, stale text confirmed verbatim at those lines) ✓.
  The replacements are internally consistent: c5/c6/c7 are present (s24 files verified), c9/c10/c11
  headers exist (command + tool + host + UTC fields verified), c15 `SET EQUALITY: PASS` at L19 ✓,
  and the "atomic set" framing (rows + sections) is the right fix for the contradiction.
- **RC2 (C16 incomplete, pending gate):** verified — `c16-divergence-review.md` is 243 lines /
  15,496 B and ends **mid-line** at `` `memdia-rs/src/lib.rs:641-735` (`#[ `` with no trailing
  newline; D1 heading (L38) vs D1′ "NOT a real divergence" (L76); D3 severe unresolved (L110,
  verdict L238); D4 heading (L178) + "D4 rescinded (pre-H8)" (L239); D5 heading at L242 is the
  last line. D2 `APPROVED (N1)` at L80 ✓. FIX2's corrected row 16 ("PRESENT, INCOMPLETE →
  criterion PENDING") and the pending-gate rewording are right.
- **RC3 (evidence/provenance assertions):** verified — original C1 header shows 03:23:47Z–03:23:59Z,
  HEAD 64fae9b, WORKTREE DIRTY with 63→72 entries and 13 modified tracked (L9/L11) ✓; final C1/C2/C3
  headers cite the frozen snapshot with `p5-final-s24-…` id and `b3944c7e…` manifest and
  `RESULT: PASS` ✓; C3 prints `11 passed in 68.27s` / `11 passed in 1.29s` and **no** `skipped`
  counter in either (grep confirmed) ✓; C14 JSON has exactly 5 top-level keys (`criterion`, `plan`,
  `cli_subcommand_check`, `fixtures`, `overall`) — no command/tool/host/UTC header ✓, and 4 fixtures
  × 7 checks all PASS + `cli_subcommand_check: PASS` ✓; C12's L83 line carries the 3 non-fatal
  license-not-encountered warnings ✓; the pre-toolchain-fix loop is rustc 1.100.1 ✓; green control
  81 passed / exit 0 ✓.
- **RC4 (snapshot descriptions):** verified — `source-snapshot-s24/manifest.json` = 691 entries =
  690 `tree/` + 1 `native/…so`, sha `dbaf5a1d…`; final = 1,542 = 1,541 + 1, sha `b3944c7e…` ✓
  (both re-hashed live). The "files physically under tree/" assumption is corrected by enumerating
  `snapshot_path`s; U24 697 / U25 1,548 top-level counts legitimately include support files
  (`verify_snapshot.py`, `manifest.sha256`, `git-info.txt`, `git-status-porcelain.txt`,
  `README.md`) ✓; the "cannot enumerate 2,231" blanket rule (FIX §7.6) is softened to a scope
  choice ✓.

## The one defect

- **§0 table, "final c1/c2/c3 headers" row:** it says `mtime 07:47:33Z`. The live mtimes are
  `07:52:11Z` (c1), `07:52:13Z` (c2), `07:52:14Z` (c3), and no file in `phase5-results/` has
  07:47:33Z. The memo's own FIX §4.4 already carries the correct values — §0 contradicts it. Fix:
  replace the single timestamp (or give the three per-file mtimes).

## Notes (non-blocking)

- The RC→section map (§5) is complete and honest about what it retains by reference (FIX §1 counts,
  §2–§3 inventory/hashes, §4.1 stale files, §6 no-hallucination script) ✓.
- `INDEX.md` is clean in git (last commit `dfdef82`); the memo's read-only claim holds ✓.
- The §1.3 replacement's "Stale files retained (6)" matches the six `c12-raw-*.txt` files ✓.

*Read-only review: INDEX, c16 review, c14 JSON, both manifests, c1/c2/c3/c8/c12/c15 evidence and
the FIX proposal re-read; no edits, no git mutations.*
