# P5-C9/C10/C11 Grep Re-run — FIX (session 26)

**Task:** revise `plans/work-p5-greps-s26.md` per the five required corrections in
`plans/review-work-p5-greps-s26.md` (CHANGES_REQUESTED): correct the criteria citation and the
C10 explanation, substantiate operand resolution, remove the unsupported session-25 environment
comparison, and correct the session-25 "reproduce unchanged" claim.

**Mode:** READ-ONLY. This file is the only write. No source, test, `PARITY.md`, decision or Git
file was modified; no test suite, build, benchmark or network call; no Git mutation.

**Capture:** 2026-12-17T13:42:07Z UTC · worktree `/home/node/work/memdio` · branch `phase5-parity`
· HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Criteria source (corrected):** `plans/phase5-exit-criteria.md` lines **13, 14, 15** define
criteria 9, 10 and 11 respectively. (The prior report's header cited lines 9, 10, 11, which are
criteria 5–7.) The C9 scope decision is the supervisor decision at `decisions.md:161–162`.

**Environment (session 26 only, captured 13:42:07Z):**
- `grep (GNU grep) 3.8`
- `GNU bash, version 5.2.15(1)-release (x86_64-pc-linux-gnu)`
- `Debian GNU/Linux 12 (bookworm)`
- kernel `7.0.0-38-generic`, architecture `x86_64`
- `pipefail` is **off** (`set -o | grep pipefail` → `pipefail        off`).

No environment-match claim against session 25 is made: `plans/work-p5-c9-c10-c11-c15-recheck-s25.md`
does not record grep, Bash, Debian or kernel versions (`grep -n -iE 'grep \(|bash|debian|linux
.*generic|kernel'` on that file → exit 1, no matches). The values above are this session-26
environment only.

---

## 1. Operand resolution and scope

The prior report inferred operand existence from raw grep exit 1; that inference is invalid
(exit 1 only means "no matching lines"; exit 2 is the usage/file error). Operand resolution was
checked separately before running the greps:

```text
ls -l tests/test_*parity*.py tests/test_codec_parity_matrix.py \
      tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs \
      PARITY.md memdio/core/encoder.py
```

`ls` exited **0**, and the glob `tests/test_*parity*.py` expanded to exactly four files:

- `tests/test_codec_parity_matrix.py`
- `tests/test_loader_pipeline_parity.py`
- `tests/test_native_python_byte_parity.py`
- `tests/test_parity_native_locator.py`

The explicit operands also exist: `tests/test_codec_parity_matrix.py` (already matched by the
glob, hence duplicated in the command's argument list), `tests/test_codec_determinism.py`,
`memdio-rs/tests/byte_parity.rs` (C9), `PARITY.md` (C10) and `memdio/core/encoder.py` (C11).
`tests/test_rust_dsp_cross_language.py` is present in the tree but is out of scope by the
supervisor decision at `decisions.md:161–162` (and is not matched by the `tests/test_*parity*.py`
glob). No grep invocation returned exit 2 at capture.

---

## 2. Results

| Criterion | Proof command | Raw exit | Inner-stage note | Proof `!` exit | Final output | Verdict |
|---|---|---:|---|---:|---|---|
| 9 — no numeric tolerance | `! grep -rnE 'pytest\.approx\|max_diff *<\|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs` | 1 | no matches | **0** | empty | **PASS** |
| 10 — no `_PyMC` authority | `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md \| grep -v 'DSP'` | 1 (filtered pipeline) | inner `_PyMC` grep exit 0 with 2 `PARITY.md` lines; both contain `DSP` and are filtered out | **0** | filtered output empty | **PASS** (empty after DSP filter) |
| 11 — no conditional ECC wire-format path | `! grep -n 'except ImportError' memdio/core/encoder.py` | 1 | no matches | **0** | empty | **PASS** (grep half) |

### Criterion 9 — no numeric tolerance

Command:
`! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs`

- Raw `grep` exit **1**, no output: no `pytest.approx`, `max_diff <…>`, or `1e-<n>` pattern in the
  resolved scoped file set.
- `! grep` exit **0** → proof holds.

### Criterion 10 — no `_PyMC` authority

Command:
`! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'`

The un-negated command is a **two-stage pipeline**, not a single grep:

1. **Stage 1 — `grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md`:**
   exit **0**, with two matching lines, both in `PARITY.md`:
   - **L20:** `_PyMC` (`tests/test_rust_dsp_cross_language.py` L163–171) appears only as a
     DSP-signal cross-check; it must not be the source of any framing/header/ECC assertion.
   - **L46:** table row N5, `_PyMC` DSP sub-reference (pointing at
     `tests/test_rust_dsp_cross_language.py` L163–171 and `dsp.rs`); its disposition says
     "byte-exact recovery only; never framing".
   - Both Stage-1 lines contain `DSP`.
2. **Stage 2 — `grep -v 'DSP'`:** filters both lines out, produces **empty output**, and exits **1**
   (no line survived). With `pipefail` off, the un-negated pipeline's exit status is Stage 2's
   **1**.
3. **Negated proof — `! grep ... | grep -v 'DSP'`:** the `!` applies to the whole pipeline
   (the shell negates the pipeline's non-zero exit), so the proof exits **0**.

Thus the evidence does **not** show that `_PyMC` is absent from the searched inputs: `_PyMC`
occurs twice in `PARITY.md` (L20, L46), and the check establishes only that no non-`DSP`
`_PyMC` line remains after filtering.

### Criterion 11 — no conditional ECC wire-format path

Command: `! grep -n 'except ImportError' memdio/core/encoder.py`

- Raw `grep` exit **1**, no output: `memdio/core/encoder.py` contains no `except ImportError`.
- `! grep` exit **0** → grep half proof holds.
- `phase5-exit-criteria.md:15` defines C11 as the grep half **plus** "parity tests above pass".
  This session ran **only the grep half**; the parity tests were not run, so C11 evidence remains
  **PARTIAL** (grep half passes; test half un-evidenced).

---

## 3. Comparison with session 25

`plans/work-p5-c9-c10-c11-c15-recheck-s25.md`:
- C9 (`:24–33`): proof `! grep` exit 0, raw grep exit 1, no matches.
- C10 (`:39–46`): proof `! grep` exit 0; the row at `:44` records only "raw pipeline without
  `!`" exit **1**, "nothing left after the `DSP` filter", with no output. It does **not** record
  the Stage-1 `_PyMC` grep output (session 26 finds two `DSP`-containing matches in `PARITY.md`).
- C11 (`:52–60`): proof `! grep` exit 0 for the grep half; test half not run (PARTIAL).

Accordingly, the prior report's statements "All three checks reproduce session 25 exactly" and
"The three exact grep checks reproduce session 25's results unchanged" are narrowed: session 26's
**final proof exits and filtered results** agree with session 25 for C9, C10 and C11, but the
C10 inner-stage behavior is not evidenced in session 25 and is **not** claimed to reproduce it.
Session 25 also records no tool/OS/kernel versions, so no environment match is claimed.

---

## 4. Summary

| Criterion | Proof (`! grep`) exit | Status (session 26) |
|---|---:|---|
| 9 | 0 | **PASS** |
| 10 | 0 | **PASS** — no non-`DSP` `_PyMC` line remains after the filter (`_PyMC` occurs at `PARITY.md:20,46`) |
| 11 | 0 | **PASS (grep half)**; test half not run → evidence still PARTIAL |

No gate is waived by this re-run; C11's test-execution half is out of scope for a read-only grep
session.

## Read-only statement

Only `grep`, `ls`, `set -o`, version commands and file reads were performed at capture. This file
is the sole write; no git mutation, test suite, build, benchmark or network call.
