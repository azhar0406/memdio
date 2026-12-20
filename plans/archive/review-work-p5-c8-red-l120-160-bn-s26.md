# REVIEW - work-p5-c8-red-l120-160-bn-s26.md

**Verdict: CHANGES_REQUESTED**

Read-only review at HEAD e1b9066 (branch phase5-parity). Only this review file was written.

## Claims re-verified (these hold)
- **Identity:** c8-red-leg-scratch-venv.txt = 35,134 B / 634 LF-terminated lines, sha256 c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46, tracked-clean. Exact.
- **40 of the 41 rows:** all are byte-identical to live except L152 (below), including the empty lines, the 4-space L135, the trailing spaces on L124/L125/L129/L160 and the fuzzy L149 message. Exact.
- **Window ASCII:** L120-160 contains no non-ASCII byte. Exact.
- **Reading of the window:** the fixture-setup failure, the require_native -> load_native frames, the raise site and the repeated ERROR block describe the live lines. Exact.

## Required changes
1. **L152 is altered.** Live L152 is __________________ ERROR at setup of test_zlib_stream_c6_1mib __________________ (18 underscores each side, 80 chars); the report quotes 20 underscores each side. Copy it exactly.
2. **The file-level ASCII claim is false.** The identity table says none in L120-L160 (the whole file is pure ASCII) and the conclusion says pure ASCII. Live, the window is ASCII but the whole file is not: L2, L56, L111, L425, L440 and L451 contain U+2014 and L19 contains two U+00B7. Say the window is pure ASCII and that the file has 7 non-ASCII lines.

## Why changes
The window is nearly exact, but one quoted line is corrupted and a file-level property is overstated.
