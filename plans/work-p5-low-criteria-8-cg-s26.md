# P5-LOW-CRITERIA-8-CG-S26 — criterion 8 exact text from phase5-exit-criteria.md

**Task:** Print criterion 8's exact text from `plans/phase5-exit-criteria.md` with
line number.
**Mode:** READ-ONLY. Only this report is written. No source, plan, decision, or
evidence file was edited; no Git mutation; no network; no benchmark.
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
| Non-ASCII on L12 (criterion 8) | **none** — pure ASCII |
| Trailing whitespace on L12 | **none** |

## 2. Criterion 8 exact text (byte-exact, L12)

**Line 12 of `plans/phase5-exit-criteria.md`:**

```
8. **Native-required gate fails when native extension is absent.** Proof: run `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` in a scratch venv without the built wheel; require nonzero exit and retain the result alongside the successful native run. **Local-only.**
```

**Byte-exact details:**
- **292 characters** (no trailing whitespace)
- **Pure ASCII** (no non-ASCII characters)
- **Newline-terminated** (trailing `0x0a`)
- **Markdown formatting:** `**bold**` for the assertion and `**Local-only.**` for the
  qualifier; backtick-delimited command string for the proof invocation; the word
  "scratch venv" is plain text (no backticks)

**Structure of the criterion text:**
- **Number + assertion:** `8. **Native-required gate fails when native extension is
  absent.**` — the **criterion number** (8) + the **bold assertion** (the
  native-required gate **fails**, i.e. exits **nonzero**, **when the native extension
  is absent**).
- **Proof:** ``run `MEMDIO_PARITY_REQUIRE=1 pytest -q
  tests/test_native_python_byte_parity.py` in a scratch venv without the built wheel;
  require nonzero exit and retain the result alongside the successful native run.`` —
  the **machine-check**: run the byte-parity test module under
  `MEMDIO_PARITY_REQUIRE=1` in a **scratch venv** (a **separate**, **clean** virtualenv
  that does **not** have the built native wheel installed); **require** a
  **nonzero exit** (i.e. the run must **fail**); **retain** the result (the failure
  output) **alongside** the successful native run (i.e. keep both the red-leg and
  green-leg outputs for comparison).
- **Qualifier:** `**Local-only.**` — the check is **local** (run on the host, not in
  CI).

## 3. Context (adjacent lines)

- **L11** (criterion 7): `7. **Opt-out/fallback leg preserves parity.** Proof:
  `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 pytest -q tests/test_codec_parity_matrix.py
  tests/test_codec_determinism.py` exits 0. **Local-only.**` — the **opt-out/fallback
  leg** (the `MEMDIO_USE_RUST=0` pure-Python arm), which **must** exit 0 (green).
- **L13** (criterion 9): `9. **Parity acceptance has no numeric tolerance.** Proof:
  `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' …` exits 0. **Local-only.**` —
  the no-tolerance grep criterion.

Criterion 8 sits **between** criterion 7 (opt-out/fallback leg, **green** arm) and
criterion 9 (no numeric tolerance). Its **distinctive feature** is that it is a
**red-leg** criterion: unlike all other criteria (which require **exit 0** = green),
criterion 8 explicitly **requires a nonzero exit** (failure). This is the **negative
control** of the required-native-parity gate: it proves that the
`MEMDIO_PARITY_REQUIRE=1` gate actually **enforces** the native extension
(a missing extension → **error**, not skip), by running the same test module in
a **scratch venv** (without the wheel) and requiring **failure**.

## 4. Read-only compliance

Commands: `wc -lc`, `sha256sum`, `git ls-files --error-unmatch`, `sed`, `grep -n`,
`cat -A`, one read-only Python byte-level scan over L12.
Only this file written; no Git mutation, no test/build, no benchmark, no network.