# P5 criteria 10 and 15 status refresh (session 25)

**Task:** refresh criterion 10 and criterion 15 status with fresh grep/set checks and evidence file
citations.
**Mode:** READ-ONLY. This file is the only write. No source, test, `PARITY.md`, decision or Git file was
modified; no test suite, build, benchmark or network call. Only `grep`, `diff`, `ls`, `git log`,
`git status` and a read-only `.venv/bin/python` set comparison.
**Capture:** 2026-12-17 (session 25), worktree `/home/node/work/memdio`, branch `phase5-parity`,
HEAD `e1b9066` (`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`). HEAD drifts under concurrent sessions.
**Criteria source:** `plans/phase5-exit-criteria.md:14` (C10) and `:19` (C15), read today.
**Inputs unchanged since the evidence capture:** `PARITY.md` and `tests/` last changed by `dfdef82`
(2026-12-17T08:28Z); neither is modified in the worktree (`git status` empty for both).

---

## 1. Criterion 10 — no `_PyMC` framing authority remains

Contract (`phase5-exit-criteria.md:14`): `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'` exits 0. Local-only.

### 1.1 Fresh run (HEAD `e1b9066`)

| Command | Exit | Meaning |
|---|---|---|
| `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md \| grep -v 'DSP'` | **0** | proof holds |
| `grep -rn '_PyMC' …` before the `DSP` filter | 0 | two matches, both carrying `DSP` (below) |

Raw matches before the filter (both filtered out by `grep -v 'DSP'`):

```
PARITY.md:20:`_PyMC` (`tests/test_rust_dsp_cross_language.py` **L163–171**) appears only as a DSP-signal cross-check; it must not be the source of any framing/header/ECC assertion.
PARITY.md:46:| N5 | `_PyMC` DSP sub-reference | `tests/test_rust_dsp_cross_language.py` L163–171 | `dsp.rs` | byte-exact recovery only; never framing | Its `_prepare_data` raises `NotImplementedError`; it defines no framing bytes |
```

No match exists in the parity test files or in `tests/test_codec_parity_matrix.py`; the only occurrences
are the two documented DSP-only notes in `PARITY.md`.

**Status: PASS** (local grep half of the criterion).

### 1.2 Evidence citations

- `phase5-results/c10-no-pymc-grep.txt` (447 B, committed by `dfdef82`): exact command, tool versions
  (grep 3.8, bash 5.2.15), host OS, UTC timestamp 2026-12-16T18:45:09Z, **exit code 0**, empty output.
- Today's rerun reproduces that exit 0 at `e1b9066` with no file change since (`dfdef82` is the last
  commit touching `PARITY.md` and `tests/`).
- Cross-reference: `plans/work-p5-c9-c10-c11-c15-recheck-s25.md` §2.

---

## 2. Criterion 15 — shipped parity documentation matches the test suite

Contract (`phase5-exit-criteria.md:19`): set-equality between filenames listed in `PARITY.md` and the
existing `tests/test_*parity*.py` files; no “approximate parity” wording. Local-only.

### 2.1 Fresh set-equality run (HEAD `e1b9066`)

| Check | Command | Exit / result |
|---|---|---|
| Shell set equality | `diff <(ls tests/test_*parity*.py \| xargs -n1 basename \| sort) <(grep -oE 'test_[A-Za-z0-9_]*parity[A-Za-z0-9_]*\.py' PARITY.md \| sort -u)` | **0** (identical, 4 vs 4) |
| Python set equality (the evidence-file form) | `.venv/bin/python -c "…glob/list/fnmatch…"` | missing `[]`, extra `[]` → **PASS** |
| Forbidden wording | `grep -niE 'approximate[[:space:]]+parity' PARITY.md` | **1** (no match) |
| Any approx wording (stricter) | `grep -niE 'approximate\|approx' PARITY.md` | **1** (no match) |

Sets compared (both directions, empty both ways):

```
tests/test_codec_parity_matrix.py
tests/test_loader_pipeline_parity.py
tests/test_native_python_byte_parity.py
tests/test_parity_native_locator.py
```

**Status: PASS** (local set-equality and wording halves of the criterion).

### 2.2 Evidence citations

- `phase5-results/c15-parity-doc-set-equality.txt` (2,342 B, committed by `dfdef82`): exact commands,
  tool versions (Python 3.11.2, grep 3.8), timestamp 2026-12-16T18:45:12Z, `SET EQUALITY: PASS`,
  forbidden-wording grep exit 1, verdict PASS.
- Today's rerun reproduces both halves at `e1b9066`, with `PARITY.md`/`tests/` unchanged since `dfdef82`.
- Cross-reference: `plans/work-p5-c9-c10-c11-c15-recheck-s25.md` §4.

---

## 3. Summary

| Criterion | Evidence file | Fresh exit at `e1b9066` | Status |
|---|---|---|---|
| 10 | `phase5-results/c10-no-pymc-grep.txt` | `! grep` 0 | **PASS (local)** |
| 15 | `phase5-results/c15-parity-doc-set-equality.txt` | diff 0; Python PASS; approx grep 1 | **PASS (local)** |

Both are local-only criteria. This refresh does not evidence C13 (CI matrix has no green run) or C16,
and no gate is waived by it.

## 4. Read-only statement

Only `grep`, `diff` over process substitution, `ls`, `git rev-parse`/`log`/`status`, `sha256sum`, file
reads and a read-only `.venv/bin/python` comparison were performed. This file is the sole write; no Git
mutation, test, build, benchmark or network call.
