# P5-C9-EVIDENCE-HEADER-S26 — C9 no-tolerance-grep evidence: header fields + exit marker (live)

**Task:** Verify, live and read-only, the criterion-9 (no numeric tolerance) evidence file's
header fields and its exit marker.
**Mode:** READ-ONLY. Only this file was written. No source, plan, decision, or evidence file
edited; no Git mutation; no network; no benchmark. The C9 grep was re-run read-only (it is itself
a no-write `grep`).
**Capture:** 2026-12-17T14:02Z (s26), branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## 1. The C9 evidence file (live, re-measured)

`phase5-results/c9-no-tolerance-grep.txt` — exactly one C9 artifact in the live tree.

| Fact | Value |
|---|---|
| Path | `phase5-results/c9-no-tolerance-grep.txt` |
| Bytes | **720** |
| Lines | 13 |
| SHA-256 | `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d` |
| File mtime | 2026-12-16 18:45:20 UTC |
| Git | tracked (`git ls-files --error-unmatch` clean) |

## 2. Exit marker (verbatim, line 11)

```
Exit code: 0 (expected: inverted grep found no matches)
Output:
    (no output — empty match set)
```

C9 is an **inverted** grep: `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' …` — it must find
**no** matches, and the `!` then yields exit 0. So "exit 0 + no output" is the green marker.

### Live re-run (read-only, current tree)

Re-running the **exact** command recorded at line 2 of the evidence file:

```
! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' \
    tests/test_*parity*.py tests/test_codec_parity_matrix.py \
    tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs
→ exit 0   (inverted grep found no matches)

raw grep (same pattern, no `!`)  → exit 1, empty output  (0 matches)
```

The exit marker **reproduces live**: the current tree has no `pytest.approx`, no `max_diff <`,
and no `1e-<n>` literal in the C9 file set.

## 3. Header fields — live verification

| Header field (evidence) | Recorded value | Live value | Match |
|---|---|---|---|
| Exact command (line 2) | `! grep -rnE 'pytest\.approx\|max_diff <\|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs` | same | ✓ (re-ran) |
| Tool version (line 3) | `grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` | `grep (GNU grep) 3.8`; `GNU bash, version 5.2.15(1)-release (x86_64-pc-linux-gnu)` | ✓ |
| Host OS (line 4) | `Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` | `Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu … x86_64` (Debian 12) | ✓ |
| UTC timestamp (line 5) | `2026-12-16T18:45:09Z` | capture-time fact (file mtime 18:45:20, same instant) | ✓ (capture) |
| Scope (lines 7–9) | verbatim C9 file set per `phase5-exit-criteria.md` + supervisor decision (`decisions.md`, 2026-12-13); `tests/test_rust_dsp_cross_language.py` out of scope, not scanned | matches `plans/phase5-exit-criteria.md:13` (same command + same out-of-scope note) | ✓ |

### File-set expansion

`tests/test_*parity*.py` expands live to exactly the 4 files named by the criterion:
`test_codec_parity_matrix.py`, `test_loader_pipeline_parity.py`, `test_native_python_byte_parity.py`,
`test_parity_native_locator.py`. The out-of-scope file `tests/test_rust_dsp_cross_language.py`
**exists** (its `abs(denom) > 1e-10` divide-by-zero guard is the documented out-of-scope case) and
is correctly **not** in the scan set.

## 4. Freshness note

The evidence header's capture timestamp is **2026-12-16T18:45:09Z**. Several scanned files carry
later mtimes (`test_loader_pipeline_parity.py` 2026-12-17 03:27, `test_native_python_byte_parity.py`
2026-12-16 18:55, `test_parity_native_locator.py` 2026-12-17 03:27, `byte_parity.rs` 2026-12-17
07:16), i.e. they were touched/re-checked-out after the 18:45Z capture instant. What matters for
C9 is **content**, not mtime, and the live re-run of the exact command on the current tree still
returns exit 0 / 0 matches — so the "no numeric tolerance" property **holds on the live tree now**,
not only at the historical capture instant. (This re-run is a no-write `grep`; it is not a
benchmark or a criterion gate re-execution.)

## 5. Summary

| Item | Value |
|---|---|
| Evidence file | 720 B, 13 L, tracked, sha256 `a3e5cb74…` |
| Recorded exit marker | `Exit code: 0` + "inverted grep found no matches" + empty output |
| Live re-run of exact command | exit 0 (inverted), raw grep exit 1 / 0 matches — **reproduced** |
| Tool versions | grep 3.8, bash 5.2.15(1) — match |
| Host | Debian 12 / Linux 7.0.0-38-generic x86_64 — match |
| Scope | verbatim C9 file set; `test_rust_dsp_cross_language.py` correctly out of scope |
| File-set expansion | `test_*parity*.py` = the 4 named files |

## Conclusion

The C9 evidence file's header fields (exact command, tool versions, host, capture timestamp, and
the verbatim scope note matching `phase5-exit-criteria.md:13`) are all accurate, and the exit
marker `Exit code: 0 (inverted grep found no matches)` is confirmed: re-running the exact command
read-only on the live tree returns exit 0 with an empty match set (raw grep exit 1 / 0 matches).
The "no numeric tolerance predicate" property holds in the current live C9 file set.