# P5-LOW-CRITERIA-10-CF-S26 — criterion 10 exact text from phase5-exit-criteria.md

**Task:** Print criterion 10's exact text from `plans/phase5-exit-criteria.md` with line number.
**Mode:** READ-ONLY. Only this report is written. No source, plan, decision, or evidence file was
edited; no Git mutation; no network; no benchmark.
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
| Non-ASCII on L14 | **none** — pure ASCII |

## 2. Criterion 10 exact text (byte-exact, L14)

**Line 14 of `plans/phase5-exit-criteria.md`:**

```
10. **No `_PyMC` framing authority remains.** Proof: `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'` exits 0. **Local-only.**
```

**Byte-exact details:**
- **181 characters** (no trailing whitespace)
- **Pure ASCII** (no non-ASCII characters)
- **Newline-terminated** (trailing `0x0a`)
- **Markdown formatting:** `**bold**` for the assertion and `**Local-only.**` for the qualifier;
  backtick-delimited command string for the proof invocation; backtick-delimited `_PyMC` for the
  symbol name

**Structure of the criterion text:**
- **Number + assertion:** `10. **No `_PyMC` framing authority remains.**` — the **criterion
  number** (10) + the **bold assertion** (no `_PyMC` framing authority remains in the
  parity test files or `PARITY.md`).
- **Proof:** `` `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py
  PARITY.md | grep -v 'DSP'` exits 0. `` — the **machine-check**: a recursive grep for the
  string `_PyMC` across the **parity test files** (`tests/test_*parity*.py`), the
  **codec-parity-matrix** test file (`tests/test_codec_parity_matrix.py`), and
  **`PARITY.md`** itself, **pipelined** through `grep -v 'DSP'` (which **excludes** lines
  containing the string `DSP`). The **`!`** inverts the grep's exit code: the pipeline
  **exits 0** **iff** no non-DSP line in the target files contains `_PyMC`. This proves
  that `_PyMC` (the **Python** reference model used for **DSP** signal processing) has
  **no framing authority** in the parity tests or `PARITY.md` — it may appear only in
  **DSP** context (excluded by `grep -v 'DSP'`).
- **Qualifier:** `**Local-only.**` — the check is **local** (run on the host, not in CI).

**Context (adjacent lines):**
- **L13** (criterion 9): `9. **Parity acceptance has no numeric tolerance.** Proof: ...`
  (the no-tolerance grep criterion; its scope note explicitly references `_PyMC` parabolic
  interpolation as out-of-scope for the tolerance grep).
- **L15** (criterion 11): `11. **No conditional ECC wire-format path remains.** Proof: ...`
  (the no-conditional-ECC grep criterion).

Criterion 10 sits between criterion 9 (no numeric tolerance) and criterion 11 (no conditional
ECC) in the 16-criterion exit list. Its **grep target** is the **`_PyMC`** symbol (the
Python reference model for DSP signal processing), specifically searching for it in the
**parity test files** and **`PARITY.md`** while **excluding** `DSP`-labeled lines. The
criterion proves that `_PyMC` has **no framing authority** — i.e., the parity tests and
`PARITY.md` do not use `_PyMC` to define or assert **framing** behavior (only DSP
cross-checks, which are explicitly excluded).

## 3. Read-only compliance

Commands: `wc -lc`, `sha256sum`, `git ls-files --error-unmatch`, `sed`, `awk`, `cat -A`,
`grep -n`, one read-only Python byte-level scan over L14.
Only this file written; no Git mutation, no test/build, no benchmark, no network.