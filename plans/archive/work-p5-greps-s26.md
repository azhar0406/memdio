# P5-C9/C10/C11 Grep Re-run (session 26)

**Task:** Rerun the exact C9, C10 and C11 grep checks read-only and record exit codes and outputs.
Criteria source: `plans/phase5-exit-criteria.md` lines 9, 10, 11.

**Mode:** READ-ONLY. This file is the only write. No source, test, `PARITY.md`, decision or Git file
was modified; no test suite, build, benchmark or network call; no git mutation (only read-only
`grep`/`ls`/`git rev-parse`).

**Capture:** 2026-12-17 (session 26), worktree `/home/node/work/memdio`, branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (short `e1b9066`) — identical to session 25's HEAD.

**Environment (matches s25):** `grep (GNU grep) 3.8`; `bash 5.2.15(1)-release x86_64-pc-linux-gnu`;
`Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64`.

**Exit-code convention** (per C9/C10/C11 proofs): each proof is `! grep …` — shell success is the
negation. Recorded for each criterion:
- `! grep` exit — the criterion's proof exit (0 = proof holds).
- raw `grep` exit — 0 = matches found, 1 = no matches, 2 = error. With `!`, proof exit 0 ⇔ raw grep 1
  (no matches). An exit of 2 would indicate a usage/file error and would invalidate the check.

**Scope note:** unchanged from s25 — supervisor decision 2026-12-13 keeps
`tests/test_rust_dsp_cross_language.py` out of scope. All file globs/explicit files resolved without
error (raw exits are 1, never 2), confirming every referenced file exists.

---

## Results

| Criterion | Proof command | Raw grep exit | Proof `! grep` exit | Output | Verdict |
|---|---|---:|---:|---|---|
| 9 — no numeric tolerance | `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs` | 1 | **0** | empty (no matches) | **PASS** |
| 10 — no `_PyMC` authority | `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md \| grep -v 'DSP'` | 1 | **0** | empty (no matches) | **PASS** |
| 11 — no conditional ECC wire-format path | `! grep -n 'except ImportError' memdio/core/encoder.py` | 1 | **0** | empty (no matches) | **PASS** (grep half) |

All three checks reproduce session 25 exactly.

### Criterion 9 — no numeric tolerance
Command: `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs`
- raw grep exit **1** (no `pytest.approx`, `max_diff <…`, or `1e-<n>` pattern in the scoped file set);
- `! grep` exit **0** → proof holds.

### Criterion 10 — no `_PyMC` authority
Command: `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'`
- The `!` negates the whole pipeline (`!` binds looser than `|`). raw pipeline exit **1** (the inner
  `_PyMC` grep finds nothing, so the `grep -v DSP` stage also outputs nothing);
- `! grep … | grep -v DSP` exit **0** → proof holds (no non-DSP `_PyMC` reference remains).

### Criterion 11 — no conditional ECC wire-format path
Command: `! grep -n 'except ImportError' memdio/core/encoder.py`
- raw grep exit **1** (`memdio/core/encoder.py` contains no `except ImportError`);
- `! grep` exit **0** → grep half proof holds.

**C11 two-half caveat:** `phase5-exit-criteria.md:15` defines the full C11 proof as the grep half above
**plus** "parity tests above pass". This session is a read-only grep re-run and executed **only the
grep half** (the test-execution half was not run — no test suite, build, or benchmark). The grep half
passes. The test-execution half remains un-evidenced here, consistent with session 25's PARTIAL note.

---

## Summary

| Criterion | Proof (`! grep`) exit | Status (session 26) |
|---|---:|---|
| 9 | 0 | **PASS** |
| 10 | 0 | **PASS** |
| 11 | 0 | **PASS (grep half)**; test half not run → evidence still PARTIAL |

The three exact grep checks reproduce session 25's results unchanged at the current HEAD. No gate is
waived by this re-run; C11's test-execution half is out of scope for a read-only grep session.

## Read-only statement
Only `grep`, `ls`, `git rev-parse` and file reads were performed. This file is the sole write; no git
mutation, no test suite, no build, no benchmark, no network call.
