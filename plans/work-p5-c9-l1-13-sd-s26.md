# P5-C9-L1-13-SD-S26 — all 13 lines of `c9-no-tolerance-grep.txt`

**Task:** quote all 13 lines of `phase5-results/c9-no-tolerance-grep.txt` verbatim.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).  **Capture time:** 2026-12-18T05:11:21Z UTC. The same range was quoted verbatim earlier as tasks `-bc/bd/bm/bo/bp/bu/bw/cb/cc/cf/cw/cz/db/de/dh/dt/ea/ee/eo/fa/facts-az/ff/gh/hj/hv/ib/if/ih/il/in/iq/iu/ix/jg/jl/jn/js/jv/jx/jz/kb/ku/lj/lm/qt/qv/re/rj/rl/rn/rs/rt/sa/sb/se`; the live source file is unchanged and the quoted bytes match theirs.

## File identity

| Item | Live value |
|---|---|
| Path | `phase5-results/c9-no-tolerance-grep.txt` |
| Size / lines | 720 B / 13 lines |
| SHA-256 | `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d` |

## All 13 lines (verbatim)

```
Exact command (run from /home/node/work/memdio):
    ! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs
Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)
Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64
UTC timestamp: 2026-12-16T18:45:09Z

Scope: verbatim criterion-9 file set per plans/phase5-exit-criteria.md and the
supervisor decision in decisions.md (2026-12-13). tests/test_rust_dsp_cross_language.py
is out of scope and was not scanned.

Exit code: 0 (expected: inverted grep found no matches)
Output:
    (no output — empty match set)
```

Empty lines: L6, L10. All lines end with a single LF.

## Result

All 13 lines quoted above: the exact inverted grep command (`pytest\\.approx|max_diff *<|1e-[0-9]` over the parity test files), tool versions (GNU grep 3.8; bash 5.2.15), host OS, UTC timestamp, the scope note (verbatim criterion-9 file set; `tests/test_rust_dsp_cross_language.py` out of scope), and `Exit code: 0` with an empty match set. 720 B, 13 lines, SHA-256 `a3e5cb74…09e1d`.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c9-l1-13-sd-s26.md` | created (this report) |
