# REVIEW — plans/work-p5-c16-ecc-probe-s25.md (session 25)

**Reviewed:** 2026-12-17 (~13:00Z), reviewer terminal, read-only. Live repo `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066`.
**Method:** the probe was re-executed with the plan's exact command and its output diffed byte-for-byte; the §3 heredoc was re-run; every hash, size, mtime, line citation, scratch file and cross-reference was checked against live files. No source, test, evidence or plan file was modified; no git mutations; no build or benchmark.

## Verdict: CHANGES_REQUESTED

The evidence reproduces perfectly; one arithmetic error in the interpretation section must be fixed.

## Required changes

1. **§6.1 heading: "12 of 14 lengths" → "11 of 14".** Recounted from the plan's own verbatim §2 output: `py_ok=False` on exactly 11 rows (len1, len31, len32, len33, len222, len224, len254, len255, len256, len447, len500); `py_ok=True` on len0, len223, len446. That also matches the stated mechanism (every non-multiple-of-223 payload, len0 being the trivial multiple). Note: the developer's status.md completion line repeats "12/14 lengths drift"; a short correcting status entry would keep the record consistent (outside this file).

## Claims verified against live files (all pass)

| Claim | Result |
|---|---|
| HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`, branch `phase5-parity`, Python 3.11.2 | ✓ |
| Scratch dir `/home/node/tmp/opencode/p5-c16-ecc-probe-s25/` with `probe_ecc.py`, `probe.out`, `status-src-before.txt`, `status-src-after.txt` | ✓ (status-src files 0 B = empty porcelain output) |
| Probe script sha256 `aecf2f8d…50a13e6` | ✓ |
| Probe writes nothing | ✓ script docstring + read source: only imports and prints |
| §1 command, exit 0 | ✓ re-executed: exit 0, stderr 0 B |
| §2 output verbatim (20 lines) | ✓ byte-identical to `probe.out` (diff clean), incl. 11 py_ok=False rows, 3 py_ok=True rows, all nat_ok=True, enc_eq=True everywhere |
| §3 heredoc: `enc_len 37 py_dec_len 37 nat_dec_len 5 nat_dec b'hello'`, `py_dec_eq_input False`, `native_version 0.1.0` | ✓ re-executed, matches exactly |
| "Matches the s24 disposition record (37 37 5 b'hello')" | ✓ `plans/work-p5-c16-deviation-disposition-fix-s24.md:57` (also `work-p5-c16-ecc-test-matrix-s24.md:69`) |
| sha256 `memdio_rs/__init__.py` `3ba5d3b0…0fdd`, `_loader.py` `e675ba99…a59e3`, `memdio-rs/src/lib.rs` `d6708630…4b12461` | ✓ |
| `.so` sha256 `d70bd1e9…f6a5`, 9,188,200 B, mtime 2026-12-17T07:47:33Z, `extension_version()` 0.1.0 | ✓ |
| `ecc_encode` L146, `ecc_decode` L163–178, `RS_NSYM = 32`, loop condition `while i + RS_NSYM <= len(data)` | ✓ line numbers and quoted condition exact |
| `memdio_rs/__init__.py` last touched `7817d95` (2026-12-13) | ✓ `git log -1` |
| `git status --porcelain -- memdio_rs memdio-rs/src` empty | ✓ |
| §5 diff vs `/tmp/opencode/c16fix/probe.out` IDENTICAL after trailing-whitespace normalization | ✓ reproduced (s24 file exists) |
| s24 probe at HEAD `dfdef82e` | ✓ commit exists (2026-12-17T08:28:07Z; 08:30Z probe capture is consistent) |
| §6.2: native corrects 1 flipped data byte and 10 flipped parity bytes; fallback no correction, ignores parity | ✓ probe source flips `range(223,233)` (10 bytes); output rows match |
| §6.3 full-frame sample counts 55,680 / 67,200 / 63,360, cross-decode both directions | ✓ output rows |
| §7 caveat: installed `.so` (C12 rebuild) not source-bound to `e1b9066`; no rebuild run | ✓ consistent; `.so` mtime predates HEAD commit (10:41:26Z) |
| §8: D3-ECC stays OPEN, blocks C16 | ✓ status.md:1150, :1178 ("D3-ECC … blocks C16", "needs source-matched rebuild") |

## Non-blocking observations (no change required)

- §6.1's "len223 and len446 agree because they are exact multiples of 223" — len0 also agrees (0 = 0×223); wording only.
- "Widened repo-wide dirty count (52 entries)" at 11:45Z is a point-in-time observation (currently 107 untracked entries, dominated by other agents' plan files); consistent in kind, not re-verifiable.
