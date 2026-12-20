# P5-C3-CRITERIA-EXACT-AE-S26 — criterion-3 exact text (with line number, byte length)

**Task:** Quote criterion 3's exact text from `plans/phase5-exit-criteria.md:7` and record its byte
length.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index, or
decision file was edited; no Git mutation; no network; no benchmark.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Source identity

| Field | Value |
|---|---|
| Path | `plans/phase5-exit-criteria.md` |
| File lines / bytes | 29 L / 6,116 B |
| File SHA-256 (16-prefix) | `3f72eb3b780c0008` |
| Git | tracked, clean |
| Criterion-3 reference | **line 7** (`:7`) |

## 2. Criterion 3, exact text (line 7, byte-exact)

> `3. **Python/native byte parity and authority/ECC guards pass.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` exits 0. **Local-only.**`

- **Line:** 7 (single line, newline-terminated, begins `3.`).
- **Byte length (L7, excluding trailing newline):** **171 bytes** — pure ASCII, so 171 chars = 171
  UTF-8 bytes.
- **Byte length (L7, including trailing newline `\n`):** **172 bytes** (171 + 1).

## 3. Structure (no re-run)

- **Requirement:** **Python/native byte parity AND authority/ECC guards pass.**
- **Proof command (75 chars):** `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py`
- **Expected:** `exits 0`.
- **Scope:** `**Local-only.**`
- **What the test file covers** (from `tests/test_native_python_byte_parity.py`, 436 L / 17,529 B,
  sha `1b7c3a75…`, 11 test functions, verified in the C3-native-tests task this session): native byte
  parity of the zlib, raw-bytes, ECC/MCRC3M, and auth/ECC guard paths, exercised under
  `MEMDIO_PARITY_REQUIRE=1` (the parity gate that turns a missing native extension into a hard
  failure, i.e. the red leg of the C8 criterion).

## 4. Cross-references (cited, not re-run)

- The C3 local evidence file `phase5-results/c3-native-python-byte-parity.txt` (11 passed, exit 0)
  realizes this criterion.
- The pairing with the C8 red leg: criterion 8 probes the **same** file (`test_native_python_byte_parity.py`)
  in a scratch venv without the built wheel, expecting **red**; criterion 3 expects **green** under the
  project venv.
- This is the AB/AC/AD series of C5-5 criterion-exact quotes plus the C1, C2, C4, C9 variants recorded
  earlier in this session — same quote-and-byte-length pattern applied to line 7.

## 5. Conclusion

Criterion 3 is quoted verbatim above from `plans/phase5-exit-criteria.md:7`. The line is **171 bytes**
(pure ASCII; 171 characters) excluding its trailing newline, or **172 bytes including** the newline.
The proof is a local-only, `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py`
run expected to exit 0. **0 discrepancies; the command was not re-run.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark.*