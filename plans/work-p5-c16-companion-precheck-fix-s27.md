# C16 Companion Pre-Check Verification — Fix Report (s27)

Follow-up to the CHANGES_REQUESTED review of `plans/work-p5-c16-companion-precheck-s27.md`
(`plans/review-work-p5-c16-companion-precheck-s27.md`). All three required changes applied.
Read-only: no source edits, no git mutation. Live verification against the current worktree
(HEAD `e1b9066`, `c1ec536` confirmed ancestor).

## Required change 1 — Check 3 (D3 Py) stale line ranges

Live `grep -n` against `memdio_rs/__init__.py` after the ECC rewrite:
- `ecc_decode`: **line 311** (`def ecc_decode(data: bytes) -> bytes:`)
- `decode`: **line 530** (`def decode(signal: List[float]) -> Optional[str]:`)

The old `:163` / `:353` citations (mirrored from the completion plan §7 `sed -n '163,178p'` and
`sed -n '353,374p'`) are stale. Confirmation of what the old ranges now show:
- `sed -n '163,165p'` → `_rs_encode` body context (`g = _rs_generator_poly(nsym)`), not `ecc_decode`.
- `sed -n '353,355p'` → the tail of `ecc_decode` (`out.extend(block[: len(block) - RS_NSYM])` / `break` / `return bytes(out)`), not `decode`.

Correct ranges: `sed -n '311,330p'` for `ecc_decode` and `sed -n '530,550p'` for `decode`
(verified live: 311 is the `def ecc_decode` line and 530 is the `def decode` line; the 311/530 blocks
contain the expected docstrings and logic). Verification is by `grep -n` on the live file, not by the
§7 sed ranges.

## Required change 2 — Check 6 (D1 encode) line discrepancy

Live `grep -n "def encode" memdio_rs/__init__.py`:
- `def encode(text: str) -> List[float]:` at **line 521** (post-ECC-rewrite).

The completion plan's §7 expected `:344` was the pre-fix (HEAD) location; post-fix line 344 is an
`i += RS_DATA_SIZE + RS_NSYM` line inside `ecc_decode`. The s27 report's `L521` is therefore correct
for the live worktree and is consistent with a fresh `grep -n`; the plan's `:344` must be ignored.
Rust side unchanged and still reproducing: `pub fn encode(text: &str) -> Vec<f64>` at
`memdio-rs/src/lib.rs:519`.

## Required change 3 — Check 1 omitted third §7 command

Added `git diff --name-status c1ec536..HEAD -- memdio-rs/src memdio_rs | head`. Live output:
```
M	memdio-rs/src/dsp.rs
M	memdio-rs/src/lib.rs
M	memdio-rs/src/multichannel.rs
```
The three changed Rust files (dsp.rs, lib.rs, multichannel.rs) are confirmed present and match the
completion plan §7 expectation exactly. No omission; the command was added to the record.

## Acceptance check

- `test -f plans/work-p5-c16-companion-precheck-fix-s27.md` — PASS (file exists)
- `grep -q 'ecc_decode'` — PASS
- `grep -q 'git diff --name-status'` — PASS
- `grep -q 'encode'` — PASS

Conclusion: all three required changes applied; companion report can cite live line numbers
(`ecc_decode:311`, `decode:530`, `encode:521`) and the full §7 check-1 command output.
