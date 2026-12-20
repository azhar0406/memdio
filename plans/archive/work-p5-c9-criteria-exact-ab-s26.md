# WORK — Criterion 9 exact text from phase5-exit-criteria.md (s26-AB)

**Task:** quote criterion 9's exact text from `plans/phase5-exit-criteria.md` with its line number.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `git status/ls-files/hash-object/log`, `grep`, and in-memory Python (`splitlines` and
UTF-8 byte counts). No source, test, evidence, plan, decision or review file was edited; no
Git-mutating command; no test or benchmark run.

**Capture:** 2026-12-17T16:21:21Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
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
tracked clean at `c1ec536`). Criteria 1–16 sit one per line on `:5`–`:20`; criterion 9 is at **L13**.

## Criterion 9 — exact text (L13)

Line number prefix added only for display. The line is **582 UTF-8 bytes / 580 characters** — the
2-byte difference comes from a single em dash (U+2014, in "out of scope — its"). This is the longest
criterion line after c14 (L18, 1,346 chars).

```
13|9. **Parity acceptance has no numeric tolerance.** Proof: `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs` exits 0. **Local-only.** Scope note (supervisor decision, 2026-12-13, in `decisions.md`): the grep runs on exactly this file set; `tests/test_rust_dsp_cross_language.py` is **out of scope** — its `abs(denom) > 1e-10` line is a divide-by-zero guard inside `_PyMC` parabolic interpolation, not an acceptance predicate, so no allowlist filter is needed.
```

The proof command is the inverted (`!`) tolerance grep
`grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' …` over the fixed file set, marked **Local-only.**,
followed by the 2026-12-13 supervisor scope note (recorded in `decisions.md`) declaring
`tests/test_rust_dsp_cross_language.py` out of scope, so no allowlist filter is needed.

## Byte-exact verification

A programmatic diff of the quoted L13 against the source `splitlines()` confirms it is **byte-exact**
(including the bold markers, backticks, the leading `!`, the regex escapes `\.` and `1e-[0-9]`,
the `*` globs, and the em dash). It also matches the verbatim criterion-9 line in
`work-p5-c1-criteria-quote-r-s26.md:38`, the prior `s26-AA` report
`work-p5-c9-criteria-exact-aa-s26.md:24`, and `work-p5-exit-citations-s26.md:44`.

## Consistency with existing reports

Every existing full quote cites the same L13 text: `work-p5-c9-criteria-exact-aa-s26.md:24`,
`work-p5-c1-criteria-quote-r-s26.md:38`, `work-p5-c9-conditional-s26.md:31`,
`work-p5-exit-citations-s26.md:44` ("Line 13 — Criterion 9"), and
`work-p5-c9-c10-c11-final-recheck-s24.md:27`. `work-p5-c8-criteria-exact-aa-s26.md:51` lists the
same 582-byte length for line 13. All cite `plans/phase5-exit-criteria.md:13`. No conflicting quote
found.

No discrepancy found.

## Verdict

Criterion 9's exact text is quoted verbatim above at **`plans/phase5-exit-criteria.md:13`** (L13,
582 B / 580 chars, one em dash) and verified byte-exact. Source file: 29 lines / 6,116 B / SHA-256
`3f72eb3b…`, tracked-clean at `c1ec536`. This was a read-only quote and identity check — no test,
build, benchmark or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c9-criteria-exact-ab-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
