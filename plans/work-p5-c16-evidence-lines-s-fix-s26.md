# WORK — C16 divergence-review evidence identity and final lines, live (s26-S)

**Task:** record the exact size, line count, SHA-256 and final 5 lines of
`phase5-results/c16-divergence-review.md` live.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `git status/ls-files/hash-object/log`, `grep`, and in-memory Python (`bytes.splitlines`
and raw-byte tail inspection). No source, test, evidence, plan, decision or review file was edited;
no Git-mutating command; no test or benchmark run.

**Capture:** 2026-12-17T15:42:54Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); only tracked change is the pre-existing
` M status.md`.

## Live identity — all four requested values

| Property | Measured live | Cross-check |
|---|---|---|
| **Size** | **15,496 bytes** | `stat` = 15,496; `wc -c` = 15,496 |
| **Line count** | **244 lines** (`splitlines()`) = **243 newline-terminated + 1 unterminated final line** | `wc -l` = 243 (counts `0x0A` bytes); `splitlines()` = 244; file does **not** end with `\n` |
| **SHA-256** | **`f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`** | Python `hashlib` = `sha256sum` (identical) |

Supporting identity facts: git blob `5c941869a5bed11544ccabb68090d2b9f5bef388`, file git-tracked
and clean (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty), mode `0o644`, mtime
2026-12-17T04:28:24Z, committed at `dfdef82`.

**Line-count note:** `wc -l` = 243 and `splitlines()` = 244 differ because the file has **no trailing
newline** — 243 lines end with `\n`, and L244 is an unterminated final line. Both figures are
reported to avoid ambiguity; "244 lines (243 terminated + unterminated L244)" is the accurate
description.

## Final 5 lines — verbatim (line number + `: ` prefix added only for display)

```text
L240: `except ImportError` on the codec path.**
L241: 
L242: ### D5 — `encode_to_signal_py` / `mc3m_bytes_to_slots` / `mc3m_slots_to_bytes` (PyO3 exports) are **not** in `memdia_rs` — **UNDOCUMENTED-DEVIATION (intentional, `plans/phase5-exit-criteria` does not forbid it)**
L243: 
L244: `memdia-rs/src/lib.rs:641-735` (`#[
```

L244 is the **unterminated final line** and ends mid-token: its last bytes are exactly
`` (`#[ `` (final byte `0x5b` = `[`), with no trailing newline. The file is **truncated** at the start
of the D5 source reference — D5 has no completed analysis or verdict. (The `memdia-rs` / `memdia_rs`
spelling in these lines is reproduced verbatim from the source; it is not corrected here.)

## Consistency with existing reports

All four values match the extensive record of this truncated evidence file:

- Size 15,496 B / `wc -l` 243 → 244 `splitlines()` / unterminated L244 / SHA-256 `f8c77bdc…c1da` /
  last 5 bytes `` (`#[ `` — `phase5-c16-truncation-companion-draft-fix-s24.md:50`,
  `phase5-c16-truncation-companion-draft-s24.md:30`, `review-p5-c16-truncation-audit-s24.md:8`,
  `review-work-p5-c16-truncation-status-note-s24.md:8`.
- Blob `5c94186` / commit `dfdef82` / mtime 04:28:24Z — `work-p5-c16-approval-status-s26.md:29`.
- Size 15,496 B / SHA-256 `f8c77bdc…` in the 37-file hash inventory —
  `review-work-p5-evidence-hash-inventory-s26.md:11`; and in `work-p5-c16-companion-verify-s24.md:44`.
- The truncation is committed and preserved byte-exact by requirement (no companion was written here)
  — `work-p5-c16-blockers-map-s24.md:18`, `review-work-p5-c16-user-brief-status-fix-s25.md:18`.

No discrepancy found.

**Memory-tool note:** `memdio decode 5186f187-…` (the s26 identity note for this file) failed with a
`CRC mismatch` error this run; that note was not used as evidence. All facts above come from live
on-disk measurement, which agrees with the cited plan/review files.

## Verdict

All four requested properties reproduce live: **15,496 bytes**, **244 lines** (243 newline-terminated
+ unterminated L244; `wc -l` = 243), **SHA-256 `f8c77bdc…c1da`**, and the final 5 lines L240–L244
ending at `` `memdia-rs/src/lib.rs:641-735` (`#[ `` with no trailing newline. Tracked-clean at
`dfdef82` with blob `5c941869…`. This was a read-only identity check — no test, completion plan,
regeneration, acceptance or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c16-evidence-lines-s-s26.md` | created (this report) |

No other workspace file was created or changed; the only tracked modification is the pre-existing
` M status.md`.
