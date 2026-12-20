# WORK — Criterion 4 exact text and byte length (s26-AE)

**Task:** quote criterion 4's exact text from `plans/phase5-exit-criteria.md:8` and record its byte
length.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,\n`sha256sum`, `git status/ls-files/hash-object/log`, `grep`, and in-memory Python (`splitlines`,\nUTF-8 encoding, byte/char counts). No source, test, evidence, plan, decision or review file was
edited; no Git-mutating command; no test or benchmark run.

**Capture:** 2026-12-17T16:34:01Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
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

Criteria 1–16 sit one per line on `:5`–`:20`; criterion 4 is at **line 8**.

## Criterion 4 — exact text (L8)

Line number prefix added only for display.

```
 8|4. **Codec matrix, including exact signal normalization and MC3M framing, passes.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py` exits 0. **Local-only.**
```

## Byte / character length (live measurement)

| Measure | Value | Method |
|---|---:|---|
| **Byte length** (content) | **185 bytes** | `len(line.encode('utf-8'))`, excluding LF |
| Bytes including trailing LF | 186 | content bytes + 1 |
| Characters (Python `len(str)`) | 185 | Unicode code points, excluding LF |
| Non-ASCII bytes | 0 | plain ASCII — chars = bytes |
| Trailing whitespace | none | `line == line.rstrip()` |
| Tabs / CR | 0 / 0 | — |

Because the line is **pure ASCII**, its byte length and character count are **identical (185)**; the
186 figure applies only when the trailing newline is included.

## Byte-exact verification

A programmatic diff of the quoted L8 against the source `splitlines()` confirms it is **byte-exact**
(including the bold markers, backticks, `MEMDIO_PARITY_REQUIRE=1`, and the test path
`tests/test_codec_parity_matrix.py`). It matches the verbatim criterion-4 line in
`work-p5-c1-criteria-quote-r-s26.md:33`, `work-p5-c4-criteria-exact-aa-s26.md:24`, and
`work-p5-c4-criteria-exact-ab-s26.md:24`.

## Consistency with existing reports

- `work-p5-c4-criteria-exact-ac-s26.md` records the **same 185-byte** length for criterion 4 — exact
  match. Its quote at `:9` uses a plain-text rendering of `MEMDIO_PARITY_REQUIRE=1 pytest -q …`
  (without backticks); the live file and the -AA-/-AB- reports carry the backticked form quoted here.
- `work-p5-c4-approval-status-s26.md:25` records the criterion-4 text at `phase5-exit-criteria.md:8`;
  `work-p5-c1-criteria-quote-r-s26.md:33` quotes the same L8 line. No conflicting length or quote
  found.
- The byte-length method and format follow the `work-p5-c10-criteria-exact-ad-s26.md` analog (which
  measured 181 bytes for criterion 10 at L14).

No discrepancy found.

## Verdict

Criterion 4 at **`plans/phase5-exit-criteria.md:8`** is quoted verbatim above and verified
byte-exact; its length is **185 bytes** (186 with the trailing LF) = 185 characters, pure ASCII, no
trailing whitespace. Source file: 29 lines / 6,116 B / SHA-256 `3f72eb3b…`, tracked-clean at
`c1ec536`. This was a read-only quote and measurement — no test, build, benchmark or file
modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c4-criteria-exact-ae-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md` (concurrent agent / pre-existing), neither made here.
