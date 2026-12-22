# WORK — P5-C8-READY-CHECK-FIX (session 23)

**Task:** address all required changes in `plans/review-p5-c8-ready-check-s23.md` by editing
`plans/work-p5-c8-ready-check-s23.md` only. **Mode:** read-only except the two plan documents; no git
mutating command. **Date:** 2026-12-17 · **Branch:** `phase5-parity` @ `64fae9b`.

## Result

`plans/work-p5-c8-ready-check-s23.md` is now **revision 2** (185 lines, was 71). All three required
changes are applied, plus a self-contained reproduction recipe. The evidence files
(`phase5-results/c8-red-leg-scratch-venv.txt`, `phase5-results/c3-native-python-byte-parity.txt`) were
**not** modified.

## Review change → edit map

| Review item | Required change | Where applied in revision 2 | What changed |
|---|---|---|---|
| 1 | Correct G6 selector claim | §3 G6 row | Replaced \"CI excludes `test_zlib_stream_c6_1mib`\" with the measured fact that `-k \"not test_c6_1mib\"` (`.github/workflows/parity.yml` **L117**) is a **no-op**: neither `test_zlib_stream_c6_1mib` nor `test_p_c08_c6_1mib` contains the contiguous substring `test_c6_1mib`. Cites the prior collect-only run (`plans/review-p5-c4-c7-mapping-s23.md` item 5: 39 tests incl. both 1 MiB IDs); states **no CI-versus-red selection difference** and hands the selector to its separately owned resolution. |
| 2 | Qualify source-state and pairing | Header, R1, §2 (new §2.1/§2.2), G3 | Header now says the two records disclose **different** dirty-state detail (c8: 3 modified paths + 4 input hashes; c3: 15 `M` lines + blob identities) and that a shared snapshot is **not proven**. R1 downgraded to **OBSERVED / PARTIAL**; records the c8 in-file green control as observed; notes that two of the four c8 hashes (`tests/_parity_native.py`, `tests/test_native_python_byte_parity.py`) are corroborated against c3 blob IDs, which strengthens but does not complete the pairing. §2.2 states common HEAD/filenames/interpreter/test count do not establish contents or that c8's green loaded the same binary as c3. **Full shared-snapshot and native binary hash/build identity are marked unverified for final acceptance**; §2.4 requires an identifiable stable snapshot plus extension sha256 + build provenance when regenerating. Present artifacts are labelled historical observations. |
| 3 | Separate review readiness from acceptance; drop unsupported reproduction claims | §0 Verdict, G4, G5, new §3.1, §2.3, §4 | Verdict changed from \"READY for review / satisfies criterion 8\" to **\"SUBMITTED FOR REVIEW — reviewable, not accepted\"**, explicitly not certifying criterion 8, the Phase 5 gate or `scripts/phase5_verify.sh`; G4 (unsafe `run_criterion8_red`, which accepts arbitrary nonzero exits) and stable-state verification stay open. G5 now says the recorded transcript is **insufficient for bit-for-bit reproduction** and points to §3.1, an exact scratch-only recipe reconstructed from the driver script. §3.1 warns that a rerun has not been tested to fail identically. §2.3/G1 state the stale c3 timestamp can be corrected only by the authorized c8/c3 evidence owner. |

## Measurements used (2026-12-17)

- **Selector no-op (review item 1).** `.github/workflows/parity.yml:117` = `-k "not test_c6_1mib"`.
  Test IDs: `tests/test_native_python_byte_parity.py:257` `test_zlib_stream_c6_1mib`;
  `tests/test_codec_parity_matrix.py:397` `test_p_c08_c6_1mib`. Neither name contains `test_c6_1mib`
  as a contiguous substring, so `-k` deselects nothing. Prior collect-only run reported 39 tests
  including both 1 MiB IDs (`plans/review-p5-c4-c7-mapping-s23.md` item 5 / line 15).
- **Hash corroboration (review item 2).** c8 sha256 → current file → c3 blob ID:
  - `tests/_parity_native.py`: sha256 `01aacb2c…` (c8 L22) = current sha256; `git hash-object` =
    `1915606819a1f60c6d08483b72f55a939eff37f7` = c3's recorded blob ID.
  - `tests/test_native_python_byte_parity.py`: sha256 `1b7c3a75…` (c8 L23) = current sha256;
    `git hash-object` = `ad877012337406fa48a776a18dfc2b794ed05a21` = c3's recorded blob ID.
  - Supplementary: all 9 blob IDs listed by c3 still match the current tree; current repo extension
    sha256 `9db3e059…` equals c3's recorded extension hash. c8 records **no** extension hash, so its
    green binary identity remains an inference.
- **Dirty-state asymmetry.** c8 L20: `M scripts/phase5_verify.sh; M tests/_parity_native.py;
  M tests/test_native_python_byte_parity.py`. c3: 15 `M` lines (14 at capture start + 1 docs file
  during the window) + 9 blob identities.
- **Reproduction source.** Driver `/tmp/opencode/c8_rerun_run.sh`, sha256
  `722fd91723b17ed8bdfb04a135c9649901ac2260edc940970c7caf0732d67520`; evidence file has 634 lines and
  contains a transcript (L480–634), not the script. Note recorded in §3.1: the driver labels the
  whole-file leg \"A\" while the evidence file labels the single-test leg \"A\" (evidence labels used).
- **Stale citation (G1).** c8 L441 cites c3 as `2026-12-16T18:48:06Z`; the c3 on disk was regenerated
  2026-12-17 03:36:38Z–03:39:54Z.

## Files

| file | status |
|---|---|
| `plans/work-p5-c8-ready-check-s23.md` | edited (revision 2, 185 lines, untracked) |
| `plans/work-p5-c8-ready-check-fix-s23.md` | this report (new) |
| `phase5-results/c8-red-leg-scratch-venv.txt` | untouched |
| `phase5-results/c3-native-python-byte-parity.txt` | untouched |
| `scripts/phase5_verify.sh`, tests, sources | untouched (no git mutation) |

## Residual (recorded in the ready-check, not fixed here)

G1 stale c3 timestamp citation → authorized evidence owner; G2 reedsolo probe cosmetic; G3 stable
snapshot + extension hash/build provenance required for final acceptance; G4 `run_criterion8_red`
unsafe (accepts arbitrary nonzero exit) → open; G5 reproduction recipe provided; G6 selector no-op →
separately owned workflow decision.
