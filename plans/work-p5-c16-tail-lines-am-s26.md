# P5-C16-TAIL-LINES-AM-S26 — Last 5 lines (verbatim) and line count of `phase5-results/c16-divergence-review.md`

**Task:** Record the last 5 lines of `phase5-results/c16-divergence-review.md` verbatim and the file's line
count.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `tail`, `cat` (with `cat -A` for whitespace), and
`git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **243 lines / 15,496 bytes**, tracked and clean (HEAD blob `5c941869…`). The last 5 lines are
quoted verbatim below. Two of them are blank line separators (`###` markdown headings are bracketed by
blank lines). The final line (line 243) ends mid-sentence with an open paren — the file's last line is not
terminated on a complete sentence.

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c16-divergence-review.md` |
| Size (bytes) | 15,496 |
| Lines (`wc -l`) | 243 |
| SHA-256 | `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` |
| Git blob | `5c941869a5bed11544ccabb68090d2b9f5bef388` |
| Tracked / clean | yes / 0 changes |

## Last 5 lines (verbatim)

```
`except ImportError` on the codec path.**

### D5 — `encode_to_signal_py` / `mc3m_bytes_to_slots` / `mc3m_slots_to_bytes` (PyO3 exports) are **not** in `memdia_rs` — **UNDOCUMENTED-DEVIATION (intentional, `plans/phase5-exit-criteria` does not forbid it)**

`memdia-rs/src/lib.rs:641-735` (`
```

Notes:

- Lines 2 and 4 of the tail (the blank lines) are empty.
- The D5 heading (line 241) contains two em dashes (—, U+2014) and labels the PyO3-export divergence as an
  **UNDOCUMENTED-DEVIATION (intentional)**.
- Line 243 ends mid-line with an open paren: `` `memdia-rs/src/lib.rs:641-735` (`` — the file's content
  appears to run past its last recorded line.

## Line count

| Measure | Value |
|---|---|
| Lines (`wc -l`) | 243 |
| Bytes (`wc -c`) | 15,496 |

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved, deleted,
or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact is this
report.

## Conclusion

`phase5-results/c16-divergence-review.md` is **243 lines / 15,496 bytes**, tracked and clean (blob
`5c941869…`). Its last 5 lines are quoted verbatim above: a trailing sentence fragment about the codec-path
`except ImportError`, a blank line, a D5 heading documenting an intentional undocumented deviation for the
PyO3-export functions (`encode_to_signal_py`, `mc3m_bytes_to_slots`, `mc3m_slots_to_bytes`), another blank
line, and a final line beginning a `memdia-rs/src/lib.rs:641-735` reference that ends with an open paren.
