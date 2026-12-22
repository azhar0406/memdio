# P5-C16-DRAFT-LINES-Y-S26 — line counts + final-line content of the 4 c16 companion draft files

**Task:** Record the exact line counts and final-line content of all 4 c16 companion draft files.
**Mode:** READ-ONLY. Only this report is written. No source, plan, decision or evidence file was
edited; no Git mutation; no network; no benchmark. Line counts via `wc -l` + `awk 'END{print NR}'`,
final lines via `awk 'END'` / `tail -c 1`, SHA-256 via `sha256sum`.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. The 4 c16 companion draft files — identity, line count, final line

All 4 are newline-terminated (`trailing byte = \n`), so `wc -l` == `awk END NR` (physical line
count) for every file.

| # | File | Lines | Bytes | SHA-256 (16-prefix) | Git | mtime |
|---:|---|---:|---:|---|---|---|
| 1 | `plans/phase5-c16-truncation-companion-draft-s24.md` | **494** | 37,000 | `7fd5e929ec78183e` | tracked | 10:30:53Z |
| 2 | `plans/phase5-c16-truncation-companion-draft-fix-s24.md` | **570** | 45,572 | `cfc6e668f41f7389` | **untracked** | 11:38:43Z |
| 3 | `plans/phase5-c16-truncation-companion-draft-fix-s24-report.md` | **43** | 2,966 | `aa2c27e585c86c42` | **untracked** | 11:38:57Z |
| 4 | `plans/review-phase5-c16-truncation-companion-draft-s24.md` | **12** | 2,198 | `931b24c80d4ee4b4` | tracked | 10:37:40Z |

Full SHA-256:
- #1 `7fd5e929ec78183ef1f4ac76d159c63072a53126f5601e55319f60787385af01`
- #2 `cfc6e668f41f7389c9391f87b31eacce8cbe7308b2a9c676cfdcf8088546b72e`
- #3 `aa2c27e585c86c429a28a5b9f67820bd729668843c6f767727b50491b4f4d317`
- #4 `931b24c80d4ee4b415a4b687654542f464c86cad477c0294250686a654ea35f4`

## 2. Final-line content (verbatim, byte-exact)

| # | Final line (L = line number) |
|---:|---|
| 1 | L494: `modified; no move, rename or deletion; no cargo, maturin, test, build or benchmark was run.` |
| 2 | L570: `rename or deletion; no cargo, maturin, test, build, benchmark or probe was run.` |
| 3 | L43: `  PENDING/BLOCKED and no route/exception/approval is selected.` |
| 4 | L12: `Original `phase5-results/c16-divergence-review.md` is byte-identical to HEAD, 15,496 bytes, 243 newlines and an unterminated final line; SHA-256 is `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`. All seven full hashes cited in the draft match their files. The draft retains A–H, the authorization gate, source-attribution caveat and pending disposition; repair-plan fix2 is not represented as approved. No source/evidence edits, Git mutation, tests, probes or benchmarks were performed.` |

- **#1** ends mid-sentence: the full closing sentence begins at L492–L494 — `...No evidence,
  source, ledger, `decisions.md`, plan-of-record or Git file was modified; no move, rename or
  deletion; no cargo, maturin, test, build or benchmark was run.`
- **#2** ends with the same read-only attestation, adding "probe": `...No evidence, source, ledger,
  `decisions.md`, plan-of-record or Git file was modified; no move, rename or deletion; no cargo,
  maturin, test, build, benchmark or probe was run.`
- **#3** (the fix report) ends on the C16 disposition: `The companion write to `phase5-results/`
  remains behind the authorization gate; C16 stays PENDING/BLOCKED and no route/exception/approval
  is selected.`
- **#4** (the review) ends with its full Verified paragraph (quoted in full above), attesting the
  original `phase5-results/c16-divergence-review.md` is byte-identical to HEAD
  (`f8c77bdc…c1da`, 15,496 B, 243 newlines + unterminated final line) and that all seven cited
  hashes match.

## 3. Conclusion

The 4 c16 companion draft files have **exact line counts 494 / 570 / 43 / 12** (all newline-
terminated, so `wc -l` == physical line count) with the final lines recorded verbatim above. Files
#1 and #4 are git-tracked; files #2 and #3 are untracked (the fix + its report, written after the
original freeze). The final lines are each file's closing read-only attestation (the draft, fix) and
C16 disposition (fix report, review). **0 discrepancies.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark.*