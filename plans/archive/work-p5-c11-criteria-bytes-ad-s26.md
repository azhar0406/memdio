# WORK — Criterion 11 exact text and byte/char length (s26-AD)

**Task:** quote criterion 11's exact text from `plans/phase5-exit-criteria.md:15` and record its byte
and character length.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `git status/ls-files/hash-object/log`, `grep`, and in-memory Python (`splitlines`,
UTF-8 encoding, byte/char counts). No source, test, evidence, plan, decision or review file was
edited; no Git-mutating command; no test or benchmark run.

**Capture:** 2026-12-17T16:27:02Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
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
| Commit / mtime / blob / mode | `c1ec536` / 2026-12-16T12:49:57Z / `b7e79fdb6f98586554a9edadd7aead5adb6c0b0c` / `0o644` |
| Byte format | LF-only (0 CR), 0 tabs |

Criteria 1–16 sit one per line on `:5`–`:20`; criterion 11 is at **line 15**.

## Criterion 11 — exact text (L15)

Line number prefix added only for display.

```
15|11. **No conditional ECC wire-format path remains.** Proof: `! grep -n 'except ImportError' memdio/core/encoder.py` exits 0; parity tests above pass. **Local-only.**
```

## Byte / character length (live measurement)

| Measure | Value | Method |
|---|---:|---|
| **Characters** (Python `len(str)`) | **165** | Unicode code points of the line content (excluding LF) |
| **UTF-8 bytes** (content) | **165** | `len(line.encode('utf-8'))`, excluding LF |
| Bytes including trailing LF | 166 | content bytes + 1 |
| Non-ASCII bytes | 0 | plain ASCII — chars = bytes |
| Trailing whitespace | none | `line == line.rstrip()` |
| Tabs / CR | 0 / 0 | — |

Because the line is **pure ASCII**, its character count and UTF-8 byte count are **identical (165)**;
the 2nd byte-based figure of 166 is only when the trailing newline is included.

## Byte-exact verification

A programmatic diff of the quoted L15 against the source `splitlines()` confirms it is **byte-exact**
(including the bold markers, backticks, the leading `!` negation, single quotes around
`except ImportError`, and the `;` before "parity tests above pass"). It matches the verbatim line in
`work-p5-c11-criteria-exact-aa-s26.md:32`, `work-p5-c11-criteria-exact-ab-s26.md:34`, and
`work-p5-c11-criteria-exact-ac-s26.md:34`.

## Consistency with existing reports

- `work-p5-c11-criteria-exact-aa-s26.md:65` records "165 chars / 166 …" for criterion 11 — consistent
  with the 165 content bytes/chars and 166 with newline measured here; the AA report also calls it a
  plain-ASCII line with no em dashes (`:13`), which matches `nonASCII=0`.
- `work-p5-c11-criteria-exact-ac-s26.md:15` likewise calls it pure ASCII; the AB report (`:34`) quotes
  the same text. All place criterion 11 at `plans/phase5-exit-criteria.md:15`.
- `review-work-p5-c11-evidence-size-s26.md:12` and `work-p5-c11-approval-status-check-s26.md:12`
  cite `:15` as exactly this text. No conflicting length or quote found.

No discrepancy found.

## Verdict

Criterion 11 at **`plans/phase5-exit-criteria.md:15`** is quoted verbatim above and verified
byte-exact; its length is **165 characters = 165 UTF-8 bytes** (166 with the trailing LF), pure ASCII,
no trailing whitespace. Source file: 29 lines / 6,116 B / SHA-256 `3f72eb3b…`, tracked-clean at
`c1ec536`. This was a read-only quote and measurement — no test, build, benchmark or file
modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c11-criteria-bytes-ad-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md` (concurrent agent / pre-existing), neither made here.
