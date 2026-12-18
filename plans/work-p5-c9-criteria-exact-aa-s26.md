# P5-C9-CRITERIA-EXACT-AA-S26 — criterion-9 exact text (with line number)

**Task:** Quote criterion 9's exact text from `phase5-exit-criteria.md` with its line number.
**Mode:** READ-ONLY. Only this report is written. No source, plan, decision or evidence file was
edited; no Git mutation; no network; no benchmark. The file was read statically; the command was
**not** re-executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Source identity (re-measured live)

| Field | Value |
|---|---|
| Path | `plans/phase5-exit-criteria.md` |
| Lines (`wc -l`) | **29** |
| Bytes (`wc -c`) | **6,116** |
| SHA-256 (16-prefix) | `3f72eb3b780c0008` |
| Git | tracked, clean |
| Criterion-9 line | **L13** |
| Criterion-9 line length | **580 characters** (single line, newline-terminated, 1 em-dash) |

## 2. Criterion 9, exact text (line 13, byte-exact)

> `9. **Parity acceptance has no numeric tolerance.** Proof: `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs` exits 0. **Local-only.** Scope note (supervisor decision, 2026-12-13, in `decisions.md`): the grep runs on exactly this file set; `tests/test_rust_dsp_cross_language.py` is **out of scope** — its `abs(denom) > 1e-10` line is a divide-by-zero guard inside `_PyMC` parabolic interpolation, not an acceptance predicate, so no allowlist filter is needed.`

Notes on the byte composition (verified live):
- **Length:** 580 characters on one line, newline-terminated.
- **One em-dash (U+2014)** at character position 420, immediately before `its `abs(denom)...`,
  separating the out-of-scope clause. No other em-dash (or en-dash) is present.

## 3. Structure of criterion 9 (no re-run)

- **Requirement:** **Parity acceptance has no numeric tolerance.**
- **Proof command:** `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py
  tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs`
  — a **negated** (inverted) grep: it passes (`exits 0`) only when the pattern
  `pytest\.approx|max_diff *<|1e-[0-9]` (any numeric-tolerance idiom) is found **nowhere** in the
  listed files.
- **File set the grep covers (6 paths, exact):**
  1. `tests/test_*parity*.py` (glob → every `*parity*` test module, including `test_codec_parity_matrix.py`,
     `test_loader_pipeline_parity.py`, `test_native_python_byte_parity.py`)
  2. `tests/test_codec_parity_matrix.py` (re-listed explicitly)
  3. `tests/test_codec_determinism.py`
  4. `memdio-rs/tests/byte_parity.rs`
- **Expected:** `exits 0`.
- **Scope:** `**Local-only.**`
- **Scope note (supervisor decision, 2026-12-13, recorded in `decisions.md`):** the grep runs on
  **exactly this file set**; `tests/test_rust_dsp_cross_language.py` is **out of scope** because its
  `abs(denom) > 1e-10` line is a **divide-by-zero guard** inside `_PyMC` parabolic interpolation,
  **not** an acceptance predicate — so no allowlist filter is required.

## 4. Cross-reference to evidence (not re-run)

Criterion 9's proof is the negated tolerance grep; the corresponding local evidence file is
`phase5-results/c9-no-tolerance-grep.txt` (720 B / 13 L, sha `a3e5cb74…`, L7 `Exit code: 0`, L9 the
empty match — i.e. the grep found no tolerance idiom). Recorded by earlier tasks in this session; not
re-run here.

## 5. Conclusion

Criterion 9 is quoted verbatim above from `plans/phase5-exit-criteria.md` **L13** (580 chars, 1
em-dash). It is a **local-only, negated-grep** criterion: proof is that
`! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]'` over the 6 listed `*parity*`/determinism/Rust
files exits 0 (no numeric tolerance present), with an explicit supervisor-decided scope note placing
`tests/test_rust_dsp_cross_language.py` (`abs(denom) > 1e-10` divide-by-zero guard) **out of scope**
so no allowlist filter is needed. **0 discrepancies; the command was not run.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark.*