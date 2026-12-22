# P5-LOW-CRITERIA-9-CD-S26 — Criterion 9 exact text from `phase5-exit-criteria.md` (line 13)

**Task:** Print the exact text of **criterion 9** from `plans/phase5-exit-criteria.md`, with its line number.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `nl`/`cat -A` (line numbers + whitespace markers),
`grep -P` (non-ASCII scan), `python3` (byte/code-point + trailing-whitespace check), and
`git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

Criterion 9 is on **line 13** of `plans/phase5-exit-criteria.md`. The file is **29 lines / 6,116 bytes**,
SHA-256 `3f72eb3b…6608df`, tracked and clean (HEAD blob `b7e79fdb…`). Criterion 9 is the item labelled
`9.` in the numbered list of exit criteria, and its exact text is reproduced below. The line is a long
single line; its only non-ASCII character is a single **em dash** (—, U+2014) in the phrase
"`** out of scope **`" (code point U+2014, byte sequence E2 80 94, shown `M-bM-^@M-^T` under `cat -A`).
There is **no trailing whitespace** on the line.

## File identity

| Property | Value |
|---|---|
| Path | `plans/phase5-exit-criteria.md` |
| Size (bytes) | 6,116 |
| Lines (`wc -l`) | 29 |
| SHA-256 | `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df` |
| Git blob | `b7e79fdb6f98586554a9edadd7aead5adb6c0b0c` |
| Tracked / clean | yes / 0 changes |

## Size / line-count / hash confirmation

| Measure | Command | Result |
|---|---|---|
| Lines | `wc -l phase5-exit-criteria.md` | 29 |
| Bytes | `wc -c phase5-exit-criteria.md` | 6,116 |
| SHA-256 | `sha256sum phase5-exit-criteria.md` | `3f72eb3b…6608df` |

## Criterion 9 — line number and exact text

**Line number:** 13 (label `9.`)

Exact text of line 13:

```
9. **Parity acceptance has no numeric tolerance.** Proof: `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs` exits 0. **Local-only.** Scope note (supervisor decision, 2026-12-13, in `decisions.md`): the grep runs on exactly this file set; `tests/test_rust_dsp_cross_language.py` is **out of scope** — its `abs(denom) > 1e-10` line is a divide-by-zero guard inside `_PyMC` parabolic interpolation, not an acceptance predicate, so no allowlist filter is needed.
```

## Notes on the text

- **Label** — `9.` (numbered criterion 9 in the list).
- **Statement** — "**Parity acceptance has no numeric tolerance.**"
- **Proof** — an inverted `grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]'` over
  `tests/test_*parity*.py`, `tests/test_codec_parity_matrix.py`,
  `tests/test_codec_determinism.py`, and `memdio-rs/tests/byte_parity.rs`, expected to exit 0 (i.e.
  no tolerance predicates found).
- **Leg** — "**Local-only.**"
- **Scope note** — a parenthetical citing a supervisor decision (`decisions.md`, 2026-12-13): the grep
  runs on exactly the file set named; `tests/test_rust_dsp_cross_language.py` is explicitly
  **out of scope** because its `abs(denom) > 1e-10` line is a divide-by-zero guard inside `_PyMC`
  parabolic interpolation, not an acceptance predicate, so no allowlist filter is needed.
- **Non-ASCII** — exactly one em dash (—, U+2014), located at byte index 420, in the phrase
  "**out of scope** — its". Everything else is pure ASCII.
- **Trailing whitespace** — none (confirmed with `cat -A` and a Python `rstrip` comparison).

## Non-ASCII inventory (line 13)

| Code point | Name | Index | Location |
|---|---|---|---|
| U+2014 | EM DASH `—` | 420 | "`** out of scope **`" → its` |

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M
memdio-issues.md` and ` M status.md` (both present before this task and untouched by it). No file was
created, moved, deleted, or modified; no Git-mutating command was run; no benchmark was executed. The
only new artifact is this report.

## Conclusion

Criterion 9 of `plans/phase5-exit-criteria.md` is on **line 13** and its exact text is printed above.
It states that parity acceptance has no numeric tolerance, proves it with an inverted `grep -rnE` for
`pytest\.approx`, `max_diff *<`, and `1e-[0-9]` over the parity test set and
`memdio-rs/tests/byte_parity.rs` (exit 0), is Local-only, and carries a scope note (supervisor decision,
`decisions.md`, 2026-12-13) that `tests/test_rust_dsp_cross_language.py` is out of scope because its
`abs(denom) > 1e-10` line is a divide-by-zero guard, not an acceptance predicate. The line's only
non-ASCII character is a single em dash (U+2014); it has no trailing whitespace.
