# WORK — Criterion 1 exact text from phase5-exit-criteria.md (s26-AA)

**Task:** quote criterion 1's exact text from `plans/phase5-exit-criteria.md` with its line number.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `git status/ls-files/hash-object/log`, `grep`, and in-memory Python (`splitlines` and
UTF-8 byte counts). No source, test, evidence, plan, decision or review file was edited; no
Git-mutating command; no test or benchmark run.

**Capture:** 2026-12-17T16:16:xxZ UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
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
tracked clean at `c1ec536`). Criteria 1–16 sit one per line on `:5`–`:20`; criterion 1 is at **L5**.

## Criterion 1 — exact text (L5)

Line number prefix added only for display. The line is **120 UTF-8 bytes / 120 characters** — plain
ASCII (0 non-ASCII bytes), no trailing whitespace.

```
 5|1. **Golden vectors are stable.** Proof: `python memdio-rs/tests/gen_parity_goldens.py --check` exits 0. **Local-only.**
```

The proof command is `python memdio-rs/tests/gen_parity_goldens.py --check` (exit 0), marked
**Local-only.**

## Byte-exact verification

A programmatic diff of the quoted L5 against the source `splitlines()` confirms it is **byte-exact**
(including the bold markers, backticks, the path `memdio-rs/tests/gen_parity_goldens.py` and the
`--check` flag). It also matches the verbatim criterion-1 line already recorded in
`work-p5-c1-criteria-quote-r-s26.md:30`.

## Consistency with existing reports

Every existing citation quotes the same L5 text: `review-work-p5-c1-check-mode-s26.md:9` ("Correct"),
`work-p5-exit-citations-s26.md:28` ("Line 5 — Criterion 1"), `work-p5-c1-review-status-s26.md:30`,
`work-p5-c1-approval-status-s26.md:29`, `work-p5-c1-check-exit-s26.md:13`,
`work-p5-c1-criteria-quote-r-s26.md:30`, and `review-work-p5-c1-check-mode-s26.md:9`. All cite
`plans/phase5-exit-criteria.md:5`. No conflicting quote found.

No discrepancy found.

**Memory-tool note:** `memdio decode 747e4971-…` (C8 criteria-exact note) and
`memdio decode 5c8a1c06-…` (C15 criteria-exact note) both failed with a `CRC mismatch` error this
run; those notes were not used as evidence. The analogous C6/C12/C13 criteria-exact reports and the
live file were used instead.

## Verdict

Criterion 1's exact text is quoted verbatim above at **`plans/phase5-exit-criteria.md:5`** (L5,
120 B / 120 chars, plain ASCII) and verified byte-exact. Source file: 29 lines / 6,116 B / SHA-256
`3f72eb3b…`, tracked-clean at `c1ec536`. This was a read-only quote and identity check — no test,
build, benchmark or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c1-criteria-exact-aa-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
