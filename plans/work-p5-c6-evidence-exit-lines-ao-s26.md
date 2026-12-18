# WORK — All exit-code lines of c6-loader-pipeline-parity-s24.txt with line numbers (s26-AO)

**Task:** quote all exit-code lines of `phase5-results/c6-loader-pipeline-parity-s24.txt` with their
line numbers.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `git status/ls-files/hash-object/log`, `grep`, and in-memory Python (`splitlines` and
UTF-8 byte counts). No source, test, evidence, plan, decision or review file was edited; no
Git-mutating command; no test or benchmark run.

**Capture:** 2026-12-17T16:50:38Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file).

## Source identity (live)

| Property | Live |
|---|---|
| File | `phase5-results/c6-loader-pipeline-parity-s24.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size / lines | 1,895 B / 24 lines (`wc -l` = 24 = `splitlines()`; newline-terminated) |
| SHA-256 | `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0` (`sha256sum` = `hashlib`, identical) |
| Commit / mtime / blob / mode | `dfdef82` / 2026-12-17T07:15:00Z / `cbcc1814e80904bd2e233f1ad7ae1a3c68378ebe` / `0o644` |
| Byte format | LF-only (0 CR), 0 tabs, 0 non-ASCII (pure ASCII) |

## Exit-code lines — verbatim (line number + `|` prefix added only for display)

A full scan of all 24 lines (case-insensitive search for `exit`, `rc=`, and manual review of every
line) finds **exactly one exit-code line**:

```
23|Exit code: 0
```

That is the only line recording an exit code; content length 12 B. The adjacent L24
`Skip/failure check       : 0 skipped, 0 failed` is a skip/failure field, not an exit-code line, so
it is not quoted here (but is consistent with exit 0). The footer region is L22 blank, L23
`Exit code: 0`, L24 skip/failure check; the pytest summary `12 passed in 11.59s` is at L20.

## Byte-exact verification

A programmatic diff of the quoted line against the source `splitlines()` confirms it is **byte-exact**.
A second check scanned every line of the file for exit-code markers: only L23 contains `Exit code`;
no other line (e.g. the `========================` separators at L1/L3/L15/L21, the full output block
L15–L21, or the provenance header L4–L13) records an exit code. Line count confirmed two ways:
`wc -l` = 24 and `splitlines()` = 24 (newline-terminated, so the conventions agree).

## Consistency with existing reports

Every prior report that cites the exit line places it at `:23` with the same text:
`work-p5-c6-evidence-exist-check-s26.md:19,55,71`, `work-p5-c6-evidence-exist-s26.md:66`,
`work-p5-c6-evidence-header-b-s26.md:30,35`, `work-p5-c6-evidence-tail-r-s26.md:21,82`,
`work-p5-c6-exit-claims-check-s26.md:28,35`, `work-p5-c6-footer-j-s26.md:32`,
`work-p5-c11-test-evidence-s24.md:88` (`:23` `Exit code: 0`), and
`work-p5-c6-evidence-lines-f-s26.md:32`. All agree: a single exit-code line at L23, `Exit code: 0`,
with 12 passed / 0 failed / 0 skipped. File identity (1,895 B / `f157e654…c08c0`) matches
`work-p5-c4567-recheck-fix-s26.md:24`, `work-p5-c6-files-s26.md:23`, and the final-s24 manifest
entry. No conflicting exit-code line or count found.

No discrepancy found.

**Memory-tool note:** `memdio decode 82094303-…` (C3 exit-lines analog note) and
`memdio decode 45d4a020-…` (C6 footer note) both failed with a `CRC mismatch` error this run; those
notes were not used as evidence. All facts come from live reads and on-disk reports.

## Verdict

The file `phase5-results/c6-loader-pipeline-parity-s24.txt` has **exactly one exit-code line**:
**L23 `Exit code: 0`**, quoted verbatim above and verified byte-exact. Source file: 1,895 B / 24
lines / SHA-256 `f157e654…c08c0`, tracked-clean at `dfdef82`, mtime 2026-12-17T07:15:00Z. This was a
read-only quote and identity check — no test, build, benchmark or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c6-evidence-exit-lines-ao-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
