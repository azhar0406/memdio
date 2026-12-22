# P5 criteria 9/10/11/15 recheck (session 25)

**Task:** rerun the grep/set-equality checks for criteria 9, 10, 11 and 15 at current HEAD and record
commands and exits.
**Mode:** READ-ONLY. This file is the only write. No source, test, `PARITY.md`, decision or Git file was
modified; no test suite, build, benchmark or network call. Only `grep`, `ls`, `git rev-parse` reads.
**Capture:** 2026-12-17 (session 25), worktree `/home/node/work/memdio`, branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (short `e1b9066`). HEAD drifts under concurrent sessions.
**Criteria source:** `plans/phase5-exit-criteria.md` lines for 9, 10, 11 and 15 (read today).

---

## 0. Exit-code convention

For each criterion the proof command is `! grep …`, i.e. the shell success is the negation. Both are recorded:

- **`! grep` exit** — the criterion's proof exit (0 = proof holds).
- **raw `grep` exit** — 0 = matches found, 1 = no matches, 2 = error. With `!`, proof exit 0 ⇔ raw grep 1 (no matches).

---

## 1. Criterion 9 — parity acceptance has no numeric tolerance

Proof (`phase5-exit-criteria.md` C9): `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs` exits 0.

| Command | Exit | Meaning |
|---|---|---|
| `! grep -rnE 'pytest\.approx\|max_diff *<\|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs` | **0** | proof holds |
| `grep -rnE …` (same, without `!`) | **1** | no matches |

**Result: PASS.** No tolerance pattern in the scoped file set. Scope unchanged (supervisor decision
2026-12-13: `tests/test_rust_dsp_cross_language.py` is out of scope). `tests/test_codec_determinism.py`
exists (confirmed by `ls`), so C9's file list was fully matched.

---

## 2. Criterion 10 — no `_PyMC` framing authority remains

Proof (`phase5-exit-criteria.md` C10): `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'` exits 0.

| Command | Exit | Meaning |
|---|---|---|
| `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md \| grep -v 'DSP'` | **0** | proof holds |
| raw pipeline without `!` | **1** | nothing left after the `DSP` filter |

**Result: PASS.** No non-DSP `_PyMC` reference in the scoped files.

---

## 3. Criterion 11 — no conditional ECC wire-format path remains

Proof (`phase5-exit-criteria.md` C11): `! grep -n 'except ImportError' memdio/core/encoder.py` exits 0; parity tests above pass.

| Command | Exit | Meaning |
|---|---|---|
| `! grep -n 'except ImportError' memdio/core/encoder.py` | **0** | no `except ImportError` in the file |

**Result: PASS for the grep half.** The second half ("parity tests above pass") was **not run** in this
task (no test suite was executed; the local 16-job matrix has never run to a conclusion per the C13/C16
records). C11's evidence status remains **PARTIAL** until the test half is evidenced.

---

## 4. Criterion 15 — shipped parity documentation matches the test suite

Proof (`phase5-exit-criteria.md` C15): a set-equality check confirms filenames listed in `PARITY.md` equal
the existing `tests/test_*parity*.py` files; confirm no “approximate parity” wording.

**Set A — files on disk** (`ls tests/test_*parity*.py`):

```
tests/test_codec_parity_matrix.py
tests/test_loader_pipeline_parity.py
tests/test_native_python_byte_parity.py
tests/test_parity_native_locator.py
```

**Set B — filenames cited in `PARITY.md`** (`grep -noE 'test_[A-Za-z0-9_]*parity[A-Za-z0-9_]*\.py' PARITY.md | sort -u`):

```
test_codec_parity_matrix.py          (L151, L183, L186)
test_loader_pipeline_parity.py        (L152)
test_native_python_byte_parity.py     (L137, L149, L182)
test_parity_native_locator.py         (L153)
```

| Check | Command | Exit / result |
|---|---|---|
| Set equality | `diff <(ls tests/test_*parity*.py \| xargs -n1 basename \| sort) <(grep -oE 'test_[A-Za-z0-9_]*parity[A-Za-z0-9_]*\.py' PARITY.md \| sort -u)` | **exit 0** (sets identical, 4 = 4, no diff lines) |
| No “approximate parity” wording | `grep -niE 'approximate\|approx' PARITY.md` | **1** (no matches) |

**Result: PASS.** The four on-disk files equal the four names cited in `PARITY.md`, and `PARITY.md`
contains no approximate-parity wording.

---

## 5. Summary

| Criterion | Proof command exit | Status this recheck |
|---|---|---|
| 9 | 0 (`! grep`) | **PASS** |
| 10 | 0 (`! grep`) | **PASS** |
| 11 | 0 (`! grep`) | **PASS (grep half)**; test half not run → evidence still PARTIAL |
| 15 | set equality holds; approx grep exit 1 | **PASS** |

These are local-only criteria results at HEAD `e1b9066`. They do not evidence C13 (CI matrix) or C16
(divergence/exception dispositions), and no gate is waived by this recheck.

## 6. Read-only statement

Only `grep`, `ls`, `diff` over process substitution, `git rev-parse` and file reads were performed. This
file is the sole write; no Git mutation, test, build, benchmark or network call.
