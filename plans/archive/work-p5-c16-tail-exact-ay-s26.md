# P5-C16-TAIL-EXACT-AY-S26 — Lines 235–244 (verbatim) of `c16-divergence-review.md`

**Task:** Quote lines 235–244 of `phase5-results/c16-divergence-review.md` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `sed`/`cat -A`/`nl` (whitespace markers), `awk`, `od`, and
`git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Line-count note (important)

The file's final line is **not terminated by a newline**. Therefore:

- `wc -l` reports **243** (it counts newline characters only).
- `awk 'END{print NR}'` reports **244** (it counts the final unterminated line as well).
- The last byte is `[` (the `[` of `` `#[ ``), confirmed via `tail -c 1 | od -c`.

So the file holds **244 lines of text content**, of which 243 are newline-terminated. The requested window
**L235–244 is the file's final 10 lines**, ending on the unterminated line 244.

## Verdict

Lines 235–244 are the closing tail of the review. They contain the tail of deviation **D3**'s conclusion and
its overall verdict (with D4 rescinded), followed by the heading for deviation **D5** (PyO3 exports not in
`memdia_rs`, an **UNDOCUMENTED-DEVIATION (intentional)**), and finally the opening of the D5 source
reference on line 244. Em dashes (—, U+2014) appear on lines 235, 239, and 242.

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c16-divergence-review.md` |
| Size (bytes) | 15,496 |
| Lines (`wc -l`) | 243 (newline count) |
| Lines (`awk` `NR`) | 244 (content lines, incl. unterminated last line) |
| SHA-256 | `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` |
| Git blob | `5c941869a5bed11544ccabb68090d2b9f5bef388` |
| Tracked / clean | yes / 0 changes |

## Lines 235–244 (verbatim, with line numbers)

```
235:	(lib.rs L160–198) can return different `Option<String>` for the same input.  This
236:	**is** the D3 finding above, re-stated.
237:	(blank)
238:	**Verdict: D3 is the only Rust silent-fallback that has no Python counterpart.
239:	D4 rescinded (pre-H8) — the H8 diff applied; the current code has no `reedsolo`
240:	`except ImportError` on the codec path.**
241:	(blank)
242:	### D5 — `encode_to_signal_py` / `mc3m_bytes_to_slots` / `mc3m_slots_to_bytes` (PyO3 exports) are **not** in `memdia_rs` — **UNDOCUMENTED-DEVIATION (intentional, `plans/phase5-exit-criteria` does not forbid it)**
243:	(blank)
244:	`memdia-rs/src/lib.rs:641-735` (`#[    ← last line, NOT terminated by a newline
```

Raw (no prefix), lines 235–244:

```
(lib.rs L160–198) can return different `Option<String>` for the same input.  This
**is** the D3 finding above, re-stated.

**Verdict: D3 is the only Rust silent-fallback that has no Python counterpart.
D4 rescinded (pre-H8) — the H8 diff applied; the current code has no `reedsolo`
`except ImportError` on the codec path.**

### D5 — `encode_to_signal_py` / `mc3m_bytes_to_slots` / `mc3m_slots_to_bytes` (PyO3 exports) are **not** in `memdia_rs` — **UNDOCUMENTED-DEVIATION (intentional, `plans/phase5-exit-criteria` does not forbid it)**

`memdia-rs/src/lib.rs:641-735` (`#[
```

## Notes on the window

- **Lines 235–236** — tail of deviation D3's conclusion: Rust `lib.rs` L160–198 can return different
  `Option<String>` for the same input, restating D3.
- **Line 237** — blank line.
- **Lines 238–240** — the review's overall verdict: D3 is the only Rust silent-fallback with no Python
  counterpart; D4 is rescinded (pre-H8), and the current code has no `reedsolo` `except ImportError` on the
  codec path.
- **Line 241** — blank line.
- **Line 242** — deviation **D5** heading (an **UNDOCUMENTED-DEVIATION (intentional)**): the PyO3 exports
  `encode_to_signal_py`, `mc3m_bytes_to_slots`, `mc3m_slots_to_bytes` are **not** in `memdia_rs`, and
  `plans/phase5-exit-criteria` does not forbid it.
- **Line 243** — blank line.
- **Line 244** — the final line: `` `memdia-rs/src/lib.rs:641-735` (`#[ `` — the opening of a Rust
  reference, **not terminated by a newline**.

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved, deleted,
or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact is this
report.

## Conclusion

Lines 235–244 of `c16-divergence-review.md` are quoted verbatim above. The file has 244 content lines (243
newline-terminated; the final line 244 is unterminated, last byte `[`). This tail window closes deviation
**D3** with its overall verdict and the rescission of D4, opens deviation **D5** (PyO3 exports not in
`memdia_rs`, intentional undocumented deviation), and ends on the unterminated source reference line 244
(` `memdia-rs/src/lib.rs:641-735` (`#[ `).
