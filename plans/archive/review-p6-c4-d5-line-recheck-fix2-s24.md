# Review — P6 C4 D5 line recheck fix 2 (s24)

**Verdict: APPROVED.** Fix2 answers both required changes from
`review-p6-c4-d5-line-recheck-fix-s24.md` with reproducible evidence, and every factual claim I
re-checked live matched.

## RC1 — post-insertion count, corrected and reproduced (verified)

- **The simulation runs.** I re-executed fix2's §3.2 script verbatim (`/tmp/opencode/c4fix2/sim.py`):
  `block_lines=14`, `orig_d5=[55, 63, 75, 86]`, `all_matches_after_insert=[55, 58, 59, 60, 77, 89,
  100]`, `addendum_matches=[58, 59, 60]`, `historical_matches=[55, 77, 89, 100]`,
  `shifted_original=[55, 77, 89, 100]`, `d5_occurrences_total=9`, `RESULT PASS`, `sim_exit=0` —
  exactly the recorded output.
- **The quoted block is 14 lines** and names D5 **5 times** across lines 58/59/60 (2+2+1) —
  matching fix2 §3.1's "3 lines, 5 occurrences" and the whole-word total of 9 (4 historical + 5).
- **The filtering rule is quoted from prep P5** (prep L216–217: `D5WORD` + `not l.startswith(">")`)
  — the exclusion of the quoted banner is stated explicitly, so the 7-vs-4 distinction is now
  auditable rather than implicit.
- **The +14 shift arithmetic checks out:** 63→77, 75→89, 86→100 (historical); heading 59→73; MD5
  lines 64→78 and 87→101. The substring simulation `[55, 58, 59, 60, 77, 78, 89, 100, 101]` with 11
  occurrences reproduces on re-run.
- Fix1's `sim [55, 77, 89, 100]` is correctly re-labelled historical-only (§4.3), and fix2 states
  both sets, the filter, the runnable script and its exit — the full RC1 package.

## RC2 — reproducible commands and narrowed claims (verified)

- **Command 9 is literal:** the five real paths (`e4-auth…`, `e6-gate…`, `manifest-pending…`,
  `.cao-tasks/20261205-phase0-resume`, `d5-deletion-readiness-20261211.md`) all return `False` on
  re-run; `find` confirms the pointer is absent anywhere in the checkout.
- **Command 14 is self-contained:** full Python source, output and exit status are all in §3.2.
- **The marker/supersession distinction is made (§4.1):** `grep -n 'D5 supersession'` → rc 1 (marker
  absent), while `grep -niE 'supersession|superseded'` → rc 0 because the file **already carries a
  whole-file `SUPERSEDED` banner at L1** pointing to `plans/phase-plan-r5.md` (exists, 54,803 B —
  verified). The claim is narrowed to "the D5-specific addendum is not yet inserted", and the banner
  is correctly noted as not naming D5, not satisfying prep §1.3, and not shifting any line.
- **The byte-invariance claim no longer rests on mtime:** §1 records a digest chain —
  `62490148…ebee8b` for the live file, the HEAD blob (`git show HEAD:… | sha256sum`), the
  prep-time live-map record (L101, mtime 04:22:02Z, untracked — all verified), the s24 snapshot
  manifest entry (L2732–2738, `captured_at 04:34:00Z` — verified), the final snapshot manifest, and
  the tree copies. The mtime (2026-12-16 12:27:45Z) is kept only as corroboration, exactly as the
  review asked.

## Other verified items

- `grep -nw D5` → {55, 63, 75, 86}; substring grep adds exactly 64/87 (`MD5`) — reproduced.
- The four D5 lines and the two policy lines (ops-docs L101/L126) quote verbatim — reproduced.
- `git ls-files`, `git diff --numstat`, `git status --porcelain` all clean; HEAD `64fae9b` with
  commit date 2026-12-16T13:25:25+00:00 — reproduced.
- fix1's cited sha256 (`51e4f15f…`, 12,972 B) matches the file on disk.
- §5 verdict rows and §6 non-claims are honest: the simulation is in-memory only, no insertion was
  made, the L1 banner is reported as fact not action, and C4 execution/link gate/decisions-id gap
  are explicitly not claimed resolved.

*Read-only review; the simulation script was re-executed once; all greps/hashes re-run once each.*
