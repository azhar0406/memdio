# Review — P5 INDEX update proposal, submit retry (developer f3235bf3), s24

**Verdict: CHANGES_REQUESTED.** The deliverable now exists and is nearly perfect: every substantive
claim reproduces (65 checks). One defect: the E3 edit block states two different line ranges for the
same deletion.

## What verifies

- **The task's own complaint is resolved:** `plans/work-p5-index-update-proposal-s24.md` (332 lines)
  is the requested deliverable — a three-way comparison of `phase5-results/INDEX.md` vs the live
  inventory vs the audit, with minimal edits E1–E8 and a 45/45 classification — and it never
  mentions the Phase 6 C6 checklist that the prior review rejected ✓.
- **Headline counts reproduce live** (re-running the §6 script's own logic): 45 top-level entries =
  37 files + 8 directories; 20 literally named in INDEX.md; 25 unlisted (17 files + 8 dirs); 0
  required-and-missing ✓.
- **INDEX.md facts:** 83 lines / 8,095 B / sha256 `d4801f33…` / mtime `04:36:25Z` / tracked and
  clean ✓; `git ls-files phase5-results` = 2,310 tracked paths with both snapshot directories and
  `git status --porcelain` empty ✓ (supersedes INDEX.md's own stale "only two committed" line 5).
- **All 17 unlisted files:** every byte size and first-16 hash matches §3.1 exactly (U1 `9ae47b0b…`
  through U17 `b092ede6…`), including the amendment sidecar's `a84a5cf7…` pairing ✓.
- **All 8 directories:** file counts 6/6/11/12/13/19/697/1,548 match U18–U25 ✓; `tree/` copies
  690/1,541 match §3.2's note ✓; U20 holds the only `chain.log`/`chain_meta.txt` ✓.
- **Row-by-row table (§2):** all 16 rows check out against live evidence — c1 PASS (both runs),
  c2-ubuntu 72 passed, c3 11 passed (canonical/-s24 with 0 skipped) + c8 green control 81 passed,
  c5 4 passed, c6 12 passed in 11.59s, c7 16 passed in 14.72s, c9 inverted-grep empty with the
  verbatim file set, c10/c11 headers present, c12 loop (107 lines, 07:46:29Z, all exit 0,
  `C12-VERDICT=PASS`), c14 JSON, c15 set-equality PASS, and c16 = 15,496 B / 243 lines truncated
  mid-D5 with the `HEAD:` blob byte-identical and the review recorded at `c1ec536` ✓. Rows 4/8/13/14
  correctly left untouched ✓.
- **§5 completeness arithmetic is exact:** rows 1–16 name 24 unique files = the 12 already named +
  the 12 newly named (U3–U14), `c2-byte_parity-ubuntu.txt` counted once ✓; 24 + 3 + 2 + 6 + 2 + 6 +
  2 = 45 ✓ — every top-level entry classified, 0 unlisted ✓.
- **§7 reconciliation table:** the audit's 31/18/13 counts are genuinely unreproducible (its §2 has
  14 rows including the canonical c12-loop row and a double-counted c8 row — both identified); the
  fix proposal's "28 listed / 9 missing / 26 unlisted" are token-level counts ✓; its row-16 "243-line
  D1–D5 review with verdicts" is indeed corrected here to PRESENT (incomplete, truncated) ✓; its
  §3.3 disposition arithmetic (12+3+2+6+2 = 25) matches ✓.
- **Provenance:** HEAD `c53a224` was correct at the 08:52:34Z capture (committed 08:51:30Z; the
  current `fba1087` came at 09:15:46Z) ✓; all E2/E4/E5/E6 line cites (11–13/15–17/19–20/22/25–26,
  48–55, 57–70, 77–83) and the kept-section ranges (1–4, 7–9, 28–35, 72–75) verify ✓; the §6 script
  reproduces its assertions ✓; the read-only claim holds (INDEX.md untouched; no git mutations by
  this task) ✓.

## The one defect

**§4.3 E3 states two different ranges for the same deletion.** The heading says "delete two
obsolete summary sections (**lines 37–46**)" while the body says "Delete **lines 37–47**: both the
… block (37–42) and the … block (44–46), **including the blank separators**". Line 46 is the c12
bullet, line 47 the trailing blank before `## Missing / not acceptable` (line 48). "Including the
blank separators" makes 37–47 the operative range; the heading's 37–46 is off by one. Unlike the
defensible boundary labels in earlier reviews, this is the same section contradicting itself —
align the heading to the body's range.

## Notes (non-blocking)

- §1.2's audit critique is fair and fully evidenced (the "11 genuinely unlisted vs 17 live"
  arithmetic checks).
- E7/E8 correctly classify support artifacts and raw runs as non-evidence; the deletion deferral
  ("separate authorized action") is the right call for a read-only proposal.

*Read-only review: §6 script re-run (45/37/8, 20/25, all 25 paths exist); INDEX.md re-measured and
re-hashed; all 17 files re-hashed and sized; 8 directories re-counted; tree/ copies re-counted;
git ls-files/status re-checked; every row claim resolved against its evidence file; the audit and
the fix proposal re-read; git status checked; no edits, no git mutations.*
