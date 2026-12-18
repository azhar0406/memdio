# Review — P6 link baseline check F (s26)

**Verdict: APPROVED**

Reviewed `plans/work-p6-link-baseline-check-f-s26.md` (12,665 B / 99 lines; SHA-256
`40eedf1f3a59d45c3d2dab8e966dfa49695b07c19ea8434fda4683c20e2ce972`) against the target, Git,
saved checker JSON/text, script, cited plans, provenance, and reviews.

- The target identity is exact: **443 lines / 46,269 B**, the reported SHA-256, tracked clean at
  `dfdef82`; `64fae9b` is an ancestor of the stated HEAD. The two earlier reviews request two and
  four corrections respectively and fix-2 is APPROVED. Later s24 reviews concern separate live
  recheck reports and do not reverse that baseline approval.
- Independent table parsing yields **86 unique baseline identities** (A=64, B=21, C=1), **22**
  distinct targets (16/5/1), and the seven-file rollup **29+25+14+9+4+3+2=86**. All 86 exact
  `(path,line,target)` tuples occur in `/home/node/tmp/opencode/e_live.json`; that capture has
  **3,175 scanned files / 890 targets / OK=531 / WARN=0 / FAIL=359**, hence exactly **273** new
  identities over the same 22 targets. The report correctly treats the original 392/218/132/0/86
  values as historical, not currently stable.
- `.cao-tasks` contains only four files under `verification/`, with zero tracked entries and zero
  commits across refs. The real phase-3 target and L320 glyph typo match. The frozen JSON is
  **2,497 B** with the stated hash, matching `provenance.md:41` and commit `336714b`.
- The report accurately identifies the minor §4/§3 citation and heading-order blemishes, the
  execution plan's split 218/132/86 versus 236/231/5 baseline, and the non-replayable historical
  matrix claim. Script constants, CLI/renderer anchors, ownership caveats, C6 prep prohibition,
  readiness/dry-run grounding, and fail-closed static logic agree with the live files.

No checker or test bodies were rerun; the existing capture and static code were inspected. No builds,
benchmarks, network calls, source edits, evidence edits, or Git mutations were performed. Only this
review file was written. `memdio search` succeeded.
