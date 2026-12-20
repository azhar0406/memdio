# WORK — Criterion 13 exact text from phase5-exit-criteria.md (s26-AA)

**Task:** quote criterion 13's exact text from `plans/phase5-exit-criteria.md` with its line number.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `git status/ls-files/hash-object/log`, `grep`, and in-memory Python (`splitlines` and
UTF-8 byte counts). No source, test, evidence, plan, decision or review file was edited; no
Git-mutating command; no test or benchmark run.

**Capture:** 2026-12-17T16:12:19Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file).

## Source identity (live)

| Property | Live |
|---|---|
| File | `plans/phase5-exit-criteria.md` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size / lines | 6,116 B / 29 lines (`wc -l` = 29 = `splitlines()`; newline-terminated) |
| SHA-256 | `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df` |
| Commit / mtime / blob | `c1ec536` / 2026-12-16T12:49:57Z / `b7e79fdb6f98586554a9edadd7aead5adb6c0b0c` |

The identity matches the s26 memory note for this file (29 lines / 6,116 B / SHA-256 `3f72eb3b…`,
tracked clean at `c1ec536`). Criteria 1–16 sit one per line on `:5`–`:20`; criterion 13 is at **L17**.

## Criterion 13 — exact text (L17)

Line number prefix added only for display. The line is **340 UTF-8 bytes / 336 characters** and
contains non-ASCII characters (the `×` multiplication signs and the `–` en dash).

```
17|13. **CI parity matrix is green for every claimed target.** Proof: `.github/workflows/parity.yml` has Ubuntu and macOS × Python 3.11–3.14 × `MEMDIO_USE_RUST=0,1`, and `gh run list --workflow=parity.yml --limit 1` identifies a successful run with all matrix jobs successful; no target silently dropped. **CI runners; no benchmark host.**
```

## Byte-exact verification

A programmatic diff of the quoted L17 against the source `splitlines()` confirms it is **byte-exact**
(including the bold markers, backticks, `×` and `–`, and the trailing `**CI runners; no benchmark
host.**`). It also matches the verbatim criterion-13 line already recorded in
`work-p5-c1-criteria-quote-r-s26.md:42`.

## Consistency with existing reports

Every existing citation quotes the same L17 text: `work-p5-c13-approval-status-s26.md:27`,
`work-p5-c13-ci-evidence-fix-s26.md:51`, `work-p5-c13-ci-evidence-s26.md:40`,
`work-p5-c13-latest-facts-s26.md:40` ("matches verbatim, including 'CI runners; no benchmark host'"),
`review-work-p5-c13-unblock-options-s26.md:9`, `phase5-ci-workflow-audit.md:9`,
`work-p5-c13-expected-k-s26.md:27`. All cite `plans/phase5-exit-criteria.md:17`. No conflicting
quote found. Note that the criterion names no evidence filename — the expected C13 artifacts are
derived from the plan (`work-p5-c13-expected-k-s26.md`), not from this line.

No discrepancy found.

## Verdict

Criterion 13's exact text is quoted verbatim above at **`plans/phase5-exit-criteria.md:17`** (L17,
340 B / 336 chars) and verified byte-exact. Source file: 29 lines / 6,116 B / SHA-256 `3f72eb3b…`,
tracked-clean at `c1ec536`. This was a read-only quote and identity check — no test, build,
benchmark or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c13-criteria-exact-aa-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
