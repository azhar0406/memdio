# P5-LOW-CRITERIA-4-CE-S26 — criterion 4 exact text from phase5-exit-criteria.md

**Task:** Print criterion 4's exact text from `plans/phase5-exit-criteria.md` with line
number.
**Mode:** READ-ONLY. Only this report is written. No source, plan, decision, or evidence
file was edited; no Git mutation; no network; no benchmark.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. File identity (live re-measure)

| Field | Value |
|---|---|
| Path | `plans/phase5-exit-criteria.md` |
| **Lines (`wc -l`)** | **29** |
| **Bytes (`wc -c`)** | **6,116 B** |
| **SHA-256** | `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df` |
| SHA-256 (16-prefix) | `3f72eb3b780c0008` |
| Git | tracked, clean |
| Final byte | `0x0a` (newline — **NL-terminated**) |
| Non-ASCII on L8 | **none** — pure ASCII |

## 2. Criterion 4 exact text (byte-exact, L8)

**Line 8 of `plans/phase5-exit-criteria.md`:**

```
4. **Codec matrix, including exact signal normalization and MC3M framing, passes.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py` exits 0. **Local-only.**
```

**Byte-exact details:**
- **185 characters** (no trailing whitespace)
- **Pure ASCII** (no non-ASCII characters)
- **Newline-terminated** (trailing `0x0a`)
- **Markdown formatting:** `**bold**` for the assertion and `**Local-only.**` for the
  qualifier; backtick-delimited command string for the proof invocation

**Structure of the criterion text:**
- **Number + assertion:** `4. **Codec matrix, including exact signal normalization and
  MC3M framing, passes.**` — the **criterion number** (4) + the **bold assertion** (the
  codec matrix — including exact signal normalization and MC3M framing — passes).
- **Proof:** `` `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py`
  exits 0. `` — the **machine-check**: run the codec-parity-matrix test module under
  `MEMDIO_PARITY_REQUIRE=1` (required-native-parity mode) in quiet mode; it must **exit
  0**.
- **Qualifier:** `**Local-only.**` — the check is **local** (run on the host, not in CI).

**Context (adjacent lines):**
- **L7** (criterion 3): `3. **Python/native byte parity and authority/ECC guards pass.**
  Proof: MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py
  exits 0. **Local-only.**`
- **L9** (criterion 5): `5. **Determinism passes.** Proof:
  MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py exits 0, including
  fresh-process hashes and seed/order goldens. **Local-only.**`

Criterion 4 sits between criterion 3 (byte-parity / authority / ECC guards) and
criterion 5 (determinism) in the 16-criterion exit list. Its **test module**
(`tests/test_codec_parity_matrix.py`) is the same 12-test module cited in the C4
evidence files (`c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` / `USE_RUST1.txt`),
which verified the codec matrix under both `MEMDIO_USE_RUST=0` and `MEMDIO_USE_RUST=1`
modes (12 tests each, both green).

## 3. Read-only compliance

Commands: `wc -lc`, `sha256sum`, `git ls-files --error-unmatch`, `sed`, `awk`,
`cat -A`, `grep -n`, one read-only Python byte-level scan over L8.
Only this file written; no Git mutation, no test/build, no benchmark, no network.