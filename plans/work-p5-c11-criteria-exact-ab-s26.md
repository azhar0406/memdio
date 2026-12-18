# WORK — Criterion 11 exact text from phase5-exit-criteria.md (s26-AB)

**Task:** quote criterion 11's exact text from `plans/phase5-exit-criteria.md` with its line number.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `git status/ls-files/hash-object/log`, `grep`, and in-memory Python (`splitlines` and
UTF-8 byte counts). No source, test, evidence, plan, decision or review file was edited; no
Git-mutating command; no test or benchmark run.

**Capture:** 2026-12-17T16:19:02Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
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
tracked clean at `c1ec536`). Criteria 1–16 sit one per line on `:5`–`:20`; criterion 11 is at **L15**.

## Criterion 11 — exact text (L15)

Line number prefix added only for display. The line is **165 UTF-8 bytes / 165 characters** — plain
ASCII (0 non-ASCII bytes), no trailing whitespace.

```
15|11. **No conditional ECC wire-format path remains.** Proof: `! grep -n 'except ImportError' memdio/core/encoder.py` exits 0; parity tests above pass. **Local-only.**
```

The proof is the inverted (`!`) grep `grep -n 'except ImportError' memdio/core/encoder.py` (exit 0
means no match) **plus** the requirement that "parity tests above pass", marked **Local-only.**

## Byte-exact verification

A programmatic diff of the quoted L15 against the source `splitlines()` confirms it is **byte-exact**
(including the bold markers, backticks, the leading `!` negation, the single quotes around
`except ImportError`, and the `;` before "parity tests above pass"). It also matches the verbatim
criterion-11 line in `work-p5-c1-criteria-quote-r-s26.md:40` and the prior `s26-AA` report
`work-p5-c11-criteria-exact-aa-s26.md:32`.

## Consistency with existing reports

Every existing citation quotes the same L15 text: `review-work-p5-c11-evidence-size-s26.md:12`
("Correct"), `work-p5-c11-approval-status-check-s26.md:12` (exact at `:15`),
`work-p5-c11-evidence-sha-check-s26.md:20`, `work-p5-exit-citations-s26.md` (Line 15 — Criterion 11),
`work-p5-c11-final-approval-s26.md:31`, `work-p5-c11-criteria-exact-aa-s26.md:32`, and
`work-p5-c1-criteria-quote-r-s26.md:40`. All cite `plans/phase5-exit-criteria.md:15`. No conflicting
quote found.

No discrepancy found.

## Verdict

Criterion 11's exact text is quoted verbatim above at **`plans/phase5-exit-criteria.md:15`** (L15,
165 B / 165 chars, plain ASCII) and verified byte-exact. Source file: 29 lines / 6,116 B / SHA-256
`3f72eb3b…`, tracked-clean at `c1ec536`. This was a read-only quote and identity check — no test,
build, benchmark or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c11-criteria-exact-ab-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
