# Review — C16 companion pre-checks (s27)

**Verdict: CHANGES_REQUESTED**

Reviewed: `plans/work-p5-c16-companion-precheck-s27.md` (read-only pre-completion checks from
`plans/work-p5-c16-completion-plan-s24.md` §7). Most checks reproduce, but two contain stale
line citations from the pre-fix `__init__.py`, and one check from §7 was dropped.

## Required changes

1. **Check 3 (D3 Py) line ranges are stale.** The report says `ecc_decode` is at
   `__init__.py:163` and `decode` at `:353` (mirroring the completion plan's §7 commands
   `sed -n '163,178p'` and `sed -n '353,374p'`). After the ECC rewrite (+185 net lines),
   `ecc_decode` is at `:311` and `decode` at `:530`. The live `sed -n '163,178p'` now shows
   the `_rs_encode` body, not `ecc_decode`; `sed -n '353,374p'` shows the remainder of
   `ecc_decode` and `_chunks`, not `decode`. Correct both ranges or state they were
   verified by `grep -n` against the live worktree, not the §7 sed ranges.

2. **Check 6 (D1 encode) line number is stale.** The report says `def encode` (Py) is at
   `L521`, matching the completion plan's §7 `grep -n "def encode"` expecting `:344`.
   Live: `def encode` is at `__init__.py:521` (post-rewrite); `:344` was the HEAD/pre-fix
   location (now an `i += RS_DATA_SIZE + RS_NSYM` line inside `ecc_decode`). The report's
   `L521` is correct for the live worktree but contradicts the plan's `:344` — note the
   discrepancy explicitly so the companion does not cite the wrong number.

3. **Check 1 omits the third §7 command.** The completion plan §7 check 1 includes
   `git diff --name-status c1ec536..HEAD -- memdio-rs/src memdio_rs | head` (shows 3
   changed Rust files: dsp.rs, lib.rs, multichannel.rs). The report drops this command.
   Add it or state it was intentionally omitted.

## Verified

- **Check 0 (file pin):** sha256 `f8c77bdc…c1da`, 15,496 B, tail ends `` `#[ `` — all
  reproduce live.
- **Check 1 (HEAD):** `e1b9066` is HEAD; `c1ec536` is an ancestor — reproduce.
- **Check 3 (D3 Rust):** `ReedSolomonECC::decode` at `lib.rs:160` and
  `decode_bytes_with_header` at `:541` — reproduce.
- **Check 4 (D4):** `grep -n "except ImportError" memdio_rs/__init__.py` → no output —
  reproduces.
- **Check 5 (D5):** `mc3m_encode_py` at `:712`, `mc3m_decode_py` at `:713` — reproduces.
- **Check 7 (H8):** `sincos_poly` in `dsp.rs:109` and `__init__.py:364,397` — reproduces.
- **Check 8 (decisions):** `v1797096405` at `:127`, `v1797096661` at `:144` — reproduces.
